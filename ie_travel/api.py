import frappe


# Moved from the Server Script "Test 120k Report API sctipt" (API method `get_report_data`).
# Endpoint: /api/method/ie_travel.api.get_report_data
#
# TODO: This never worked and is kept only as a placeholder for what needs to be built.
# It reads Report *records* (the report's definition) instead of running "Test 120k Report",
# so `row["account"]` and the debit/credit columns do not exist. To make it work, run the report
# (e.g. frappe.desk.query_report.run) and build the chart from its result rows.
@frappe.whitelist(methods=["GET"])
def get_report_data() -> dict:
	report = frappe.get_all("Report", filters={"name": "Test 120k Report"}, fields=["*"])

	labels = []
	debit_values = []
	credit_values = []
	balance_values = []

	for row in report:
		labels.append(row["account"])
		debit_values.append(row["Total Debit"])
		credit_values.append(row["Total Credit"])
		balance_values.append(row["Balance"])

	return {
		"labels": labels,
		"datasets": [
			{"name": "Total Debit", "values": debit_values},
			{"name": "Total Credit", "values": credit_values},
			{"name": "Balance", "values": balance_values},
		],
	}
