import frappe

def execute():
    frappe.db.sql("""UPDATE `tabCourse` SET course_name='C Foundations' WHERE course_name='BBA'""")
    frappe.db.commit()