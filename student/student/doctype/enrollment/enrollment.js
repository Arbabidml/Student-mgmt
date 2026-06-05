frappe.ui.form.on("Enrollment", {
    refresh(frm) {
        frm.set_query("course", () => {
            return {
                filters: [["seats", ">", 0]]
            };
        });
    },
    course(frm) {
        if (frm.doc.course) {
            frappe.db.get_value("Course", frm.doc.course, "course_fee", (r) => {
                frm.set_value("course_fee", r.course_fee);
            });
        }
    },
    registration_fee(frm) {
        frm.set_value("total_fee", frm.doc.course_fee + frm.doc.registration_fee);
    },
    course_fee(frm) {
        frm.set_value("total_fee", frm.doc.course_fee + frm.doc.registration_fee);
    },
    validate(frm) {
        if (frm.doc.course_credit < 5 && frm.doc.semester > 4) {
            frappe.throw("You cannot enroll for this course.");
        }
    },
    onload(frm) {
        frm.set_intro(
            "Course Enrollment is open only for 3 more days. Students should hurry to enroll!"
        );
    },
});
