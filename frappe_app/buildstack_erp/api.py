"""Whitelisted Frappe API endpoints for BuildStack Construction, EPC & Real Estate Builder ERP."""
try:
    import frappe
except ImportError:
    frappe = None


def _whitelist(fn):
    return frappe.whitelist()(fn) if frappe else fn


@_whitelist
def get_erp_dashboard():
    """Return high-level KPI metrics for React frontend integration."""
    if not frappe:
        return {"status": "standalone", "app": "buildstack_erp"}
    return {
        "app": "buildstack_erp",
        "doctypes": ['Site Project', 'RA Bill', 'Material GRN', 'BOQ Item'],
    }


def sync_daily_summary():
    """Scheduled daily job for automated notifications and ledger sync."""
    if frappe:
        frappe.logger().info("Running daily summary sync for buildstack_erp")
