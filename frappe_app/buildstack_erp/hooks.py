app_name = "buildstack_erp"
app_title = "BuildStack Construction, EPC & Real Estate Builder ERP"
app_publisher = "Shyamkumar Pandey"
app_description = "Full-Stack Construction & Developer ERP — Sites, BOQ Estimation, Contractor RA Bills & Material GRN"
app_email = "shyam@samwadini.in"
app_license = "MIT"

required_apps = ["frappe"]

scheduler_events = {
    "daily": [
        "buildstack_erp.api.sync_daily_summary"
    ]
}
