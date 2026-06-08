import frappe
from frappe.model.document import Document
from frappe.model.mapper import get_mapped_doc

class Assignment(Document):
    def after_insert(self):
        frappe.get_doc({
            "doctype": "ToDo",
            "description": self.assignment_details,
            "date": frappe.utils.today(),
            "reference_type": "Assignment",
            "reference_name": self.name,
            "status": "Open"
        }).insert(ignore_permissions=True)

    def after_save(self):
        frappe.log_error("after_save triggered", "Assignment Debug")
        frappe.enqueue(
            "student.tasks.update_grade_from_assignment",
            queue="long"
        )

@frappe.whitelist()
def make_todo(target_doc=None):
    referenceType = frappe.flags.args.referenceType
    source_name = frappe.flags.args.source_name
    def set_hardCoded_values(source, target):
        _set_hardCoded_values(referenceType, source, target)

    try:
        target_doc = get_mapped_doc(
            referenceType,
            source_name,
            {
                referenceType: {
                    "doctype": "ToDo",
                    "field_map": {
                        "name": "reference_name",
                        "doctype": "reference_type",
                    },
                    "field_no_map": ["date"],
                }
            },
            target_doc,
            set_hardCoded_values,
        )
        return target_doc
    except Exception as exp:
        frappe.log_error(exp)

def _set_hardCoded_values(referenceType, source, target):
    target.description = f"Assignment: {source.assignment_details}"
    target.assigned_by = frappe.session.user