frappe.ui.form.on("Student", {
    refresh(frm) {
        frm.add_custom_button("Get Assignment Details", () => {
            frappe.call({
                method: "frappe.client.get_list",
                args: {
                    doctype: "Assignment",
                    filters: [["student", "=", frm.doc.name]],
                    fields: ["student", "course", "semester", "assignment_details"],
                    order_by: "modified desc",
                    limit: 1
                },
                callback(r) {
                    if (r.message && r.message.length > 0) {
                        let a = r.message[0];
                        frappe.msgprint({
                            title: "Latest Assignment",
                            message: `Course: ${a.course}<br>Semester: ${a.semester}<br>Details: ${a.assignment_details}`,
                            indicator: "blue"
                        });
                    } else {
                        frappe.msgprint("No assignments found for this student.");
                    }
                }
            });
        });
    }
});