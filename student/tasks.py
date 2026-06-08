import frappe
from frappe.utils import today

def update_attendance():
    attendance = frappe.db.get_all(
        "Student Attendance",
        filters={"date": today()},
        fields=["name"]
    )

    for record in attendance:
        doc = frappe.get_doc("Student Attendance", record.name)
        for row in doc.students_present:
            frappe.db.sql("""
                UPDATE `tabStudent` 
                SET attendencce_count = COALESCE(attendencce_count, 0) + 1
                WHERE name = %s
            """, row.student)
    
    frappe.db.commit()

def update_grade_from_assignment():
    students = frappe.db.sql("""
        SELECT student, MAX(marks) as max_marks 
        FROM `tabAssignment` 
        GROUP BY student
    """, as_dict=True)

    for s in students:
        marks = s.max_marks or 0

        if marks >= 90:
            grade = "A"
        elif marks >= 75:
            grade = "B"
        elif marks >= 60:
            grade = "C"
        else:
            grade = "D"

        frappe.db.set_value("Student", s.student, "grade", grade)

    frappe.db.commit()