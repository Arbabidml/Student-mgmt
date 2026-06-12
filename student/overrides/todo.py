import frappe
from frappe.desk.doctype.todo.todo import ToDo

class CustomToDo(ToDo):
    def on_update(self):
        frappe.log_error("CustomToDo on_update triggered", "ToDo Override")
        super().on_update()