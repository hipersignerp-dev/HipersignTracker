# Hipersign Tracker (HiperTracker)

Field force tracking for Hipersign ERP / ERPNext: live map, trip plans with stops,
places and geofences with visit logs, phone check-in and attendance, over-speed and
"GPS switched off" alerts, leave and fuel claims, and reports. It works with the
HiperTracker phone app.

Packaged from the HiperTracker module built on nexus365.hipersignerp.cloud.

## Requirements

- Frappe / ERPNext v15 or v16
- HRMS (leave, attendance and expense claims)
- **Server Scripts must be enabled on the bench.** HiperTracker's screens and the
  phone app's APIs are Server Scripts:

  ```
  bench set-config -g server_script_enabled 1
  ```

- Optional: Frappe CRM. The location fields and map on CRM Lead, CRM Deal and
  CRM Organization are added only when CRM is installed.

## Install

Through Frappe Press: add the app from GitHub
(`hipersignerp-dev/HipersignTracker`, branch `main`), deploy the bench, then install
**Hipersign Tracker** on the site.

Or on a bench:

```
bench get-app https://github.com/hipersignerp-dev/HipersignTracker
bench --site your.site install-app hipersign_tracker
```

Then open **HiperTracker** from the desk, go to **HiperTracker Settings** to enter
your GPS server and map settings, and give staff the **HiperTracker User** or
**HiperTracker Manager** role.

## What the app contains

| Part | Where |
| --- | --- |
| DocTypes: Device, Position, Trip Plan (+ Trip Stop), Geofence, Geofence Visit, Settings | `hipersign_tracker/hipertracker/doctype/` |
| Server Scripts (APIs used by the dashboard and the phone app, scheduler jobs) | `hipersign_tracker/setup/records/server_script.json` |
| Client Scripts (maps on forms and lists, location pickers on Customer, Lead, CRM ...) | `setup/records/client_script.json` |
| Dashboard, Live Map, Console and Attendance blocks | `setup/records/custom_html_block.json` |
| Reports: Daily Distance, Trips, Stops, Speeding, Place Visits | `setup/records/report.json` |
| Workspace, sidebar and desktop icon | `setup/records/workspace*.json`, `sidebar.json`, `desktop_icon.json` |
| Location custom fields on Customer, Supplier, Lead, Opportunity, Prospect, CRM docs; Vehicle and Expense Claim fields | `setup/records/custom_field.json` |
| Roles: HiperTracker Manager, HiperTracker User | `setup/records/role.json` |

The records are created on install and brought back in line with the app on every
`bench migrate`. To change HiperTracker for every site, change it in this repo; a
change made directly on one site is overwritten by the app at the next migrate.

## License

MIT
