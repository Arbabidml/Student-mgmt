import frappe

def execute():
    frappe.db.sql("""
        UPDATE `tabStudent` s
        JOIN `tabEnrollment` e ON e.participant = s.name
        SET s.status = 'Active'
        WHERE e.semester <= 3
    """)
    frappe.db.commit()