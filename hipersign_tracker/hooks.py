app_name = "hipersign_tracker"
app_title = "Hipersign Tracker"
app_publisher = "Hipersign ERP"
app_description = "HiperTracker - field force tracking for Hipersign ERP: live map, trip plans, places and geofences, check-in, leave and fuel claims, with the HiperTracker phone app."
app_email = "hipersignerp@gmail.com"
app_license = "mit"
app_logo_url = "/assets/hipersign_tracker/images/hipertracker-logo.png"

required_apps = ["erpnext", "hrms"]

add_to_apps_screen = [
	{
		"name": "hipersign_tracker",
		"logo": "/assets/hipersign_tracker/images/hipertracker-logo.png",
		"title": "HiperTracker",
		"route": "/app/hipertracker",
	}
]

# Install / migrate
# ------------------
# Server Scripts, Client Scripts, HTML blocks, reports, workspace and sidebar
# ship as JSON in setup/records and are (re)applied on install and migrate.
before_install = "hipersign_tracker.setup.install.before_install"
after_install = "hipersign_tracker.setup.install.after_install"
after_migrate = "hipersign_tracker.setup.install.after_migrate"
