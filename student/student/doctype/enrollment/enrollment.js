frappe.ui.form.on("Enrollment", {
    registration_fee(frm) {
        frappe.msgprint("Running");
        frm.set_value("total_fee", frm.doc.course_fee + frm.doc.registration_fee);
    },
    course_fee(frm) {
        frappe.msgprint("Running");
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
