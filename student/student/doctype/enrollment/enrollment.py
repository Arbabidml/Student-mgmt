import frappe
from frappe.model.document import Document

class Enrollment(Document):
    def before_save(self):
        course_doc = frappe.get_doc("Course", self.course)
        available = int(course_doc.seats)
        if available <= 0:
            frappe.throw(
                f"Cannot enroll in {course_doc.course_name}. Available Seats: {available}"
            )
        course_doc.seats = available - 1
        course_doc.save()
    def on_submit(self):
        course = frappe.get_doc("Course", self.course)
        if course.seats <= 0:
            frappe.throw("No seats available for this course")
        course.seats -= 1
        course.save(ignore_permissions=True)

    def after_insert(self):
        frappe.get_doc({
            "doctype": "ToDo",
            "description": f"Student: {self.participant}\nCourse Fee: {self.course_fee}",
            "reference_type": "Enrollment",
            "reference_name": self.name,
            "status": "Open"
        }).insert(ignore_permissions=True)
        frappe.db.commit()
