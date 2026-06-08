import frappe

def execute():
    frappe.db.sql("""ALTER TABLE `tabStudent` CHANGE `first_name` `student_name` VARCHAR(140)""")
    frappe.db.commit()