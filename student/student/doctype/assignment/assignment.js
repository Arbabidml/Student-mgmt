frappe.ui.form.on("Assignment", {
    setup(frm){
        frm.make_methods={
            "ToDo":()=>{
                frappe.model.open_mapped_doc({
                    method: "student.student.doctype.assignment.assignment.make_todo",
            
                    args:{
                        referenceType:"Assignment",
                        source_name:frm.doc.name
                    }
                })
            }
        }
    },
    course(frm) {
        console.log("Selected course:", frm.doc.course);
        apply_student_filter(frm);
    },
    semester(frm) {
        console.log("Selected semester:", frm.doc.semester);
        apply_student_filter(frm);
    }
});
function apply_student_filter(frm) {
    let filters = [];
    if (frm.doc.course) {
        filters.push(["course", "=", frm.doc.course]);
    }
    if (frm.doc.semester) {
        filters.push(["semester", "=", frm.doc.semester]);
    }
    if (filters.length > 0) {
        frappe.call({
            method: "frappe.client.get_list",
            args: {
                doctype: "Enrollment",
                filters: filters,
                fields: ["participant"],
                limit: 100
            },
            callback(r) {
                if (r.message && r.message.length > 0) {
                    let students = r.message.map(e => e.participant);
                    frm.set_query("student", () => {
                        return { filters: [["name", "in", students]] };
                    });
                    frm.refresh_field("student");
                } else {
                    frappe.msgprint("No students found.");
                    frm.set_query("student", () => {
                        return { filters: [["name", "in", [""]]] };
                    });
                }
            }
        });
    } else {
        frm.set_query("student", () => { return {}; });
    }
}
