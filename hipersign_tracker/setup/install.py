# Copyright (c) 2026, Hipersign ERP and contributors
# For license information, please see license.txt
"""Install / migrate hooks for HiperTracker.

HiperTracker's screens and APIs were built as site records (Server Scripts,
Client Scripts, Custom HTML Blocks, Reports, Workspace, Sidebar ...).
They ship in ``setup/records/*.json`` and are created or updated on every
install and migrate, so a new bench/site gets exactly the same HiperTracker.

Records that point at a DocType the site does not have (e.g. Frappe CRM's
"CRM Lead" when the CRM app is not installed) are skipped quietly.
"""

import json
import os

import frappe

APP = "hipersign_tracker"
MODULE = "HiperTracker"
RECORDS_DIR = os.path.join(os.path.dirname(__file__), "records")

# file name -> DocType, in the order they must be created
RECORDS = [
	("role", "Role"),
	("custom_field", "Custom Field"),
	("custom_html_block", "Custom HTML Block"),
	("report", "Report"),
	("server_script", "Server Script"),
	("client_script", "Client Script"),
	("workspace", "Workspace"),
	("workspace_sidebar", "Workspace Sidebar"),
	("sidebar", "Sidebar"),
	("desktop_icon", "Desktop Icon"),
]

# field on each record that names the DocType it belongs to
TARGET_FIELD = {
	"Custom Field": "dt",
	"Client Script": "dt",
	"Server Script": "reference_doctype",
	"Report": "ref_doctype",
}


def before_install():
	"""If HiperTracker was first built on this site by hand (custom module),
	hand the module over to this app so its DocTypes are synced from the app."""
	if frappe.db.exists("Module Def", MODULE):
		frappe.db.set_value("Module Def", MODULE, {"app_name": APP, "custom": 0}, update_modified=False)
	for name in frappe.get_all("DocType", filters={"module": MODULE, "custom": 1}, pluck="name"):
		frappe.db.set_value("DocType", name, "custom", 0, update_modified=False)


def after_install():
	sync_records()
	_warn_if_server_scripts_off()


def after_migrate():
	sync_records()


def sync_records():
	for filename, doctype in RECORDS:
		if not frappe.db.exists("DocType", doctype):
			continue
		path = os.path.join(RECORDS_DIR, filename + ".json")
		if not os.path.exists(path):
			continue
		with open(path) as f:
			rows = json.load(f)
		for row in rows:
			_upsert(doctype, row)
	frappe.db.commit()
	frappe.clear_cache()


def _upsert(doctype, row):
	row = dict(row)
	target_field = TARGET_FIELD.get(doctype)
	target = row.get(target_field) if target_field else None
	if target and not frappe.db.exists("DocType", target):
		return  # e.g. CRM Lead on a site without Frappe CRM

	name = row.get("name")
	savepoint = "hipertracker_sync"
	frappe.db.savepoint(savepoint)
	try:
		if name and frappe.db.exists(doctype, name):
			doc = frappe.get_doc(doctype, name)
			row.pop("name", None)
			doc.update(row)
			doc.flags.ignore_permissions = True
			doc.flags.ignore_links = True
			doc.save()
		else:
			doc = frappe.get_doc({"doctype": doctype, **row})
			doc.flags.ignore_permissions = True
			doc.flags.ignore_links = True
			doc.insert(set_name=name or None)
	except Exception:
		frappe.db.rollback(save_point=savepoint)
		frappe.log_error(title=f"HiperTracker: could not sync {doctype} {name}")


def _warn_if_server_scripts_off():
	try:
		from frappe.utils.safe_exec import is_safe_exec_enabled

		enabled = is_safe_exec_enabled()
	except Exception:
		enabled = bool(frappe.conf.get("server_script_enabled"))
	if not enabled:
		print(
			"\nHiperTracker: Server Scripts are switched off on this bench. "
			"HiperTracker's screens and the phone app need them. Turn them on with:\n"
			"  bench set-config -g server_script_enabled 1\n"
		)
