frappe.ui.form.on('ToDo', {
    refresh(frm) {
        console.log('ToDo refresh triggered', frm);
    },
    after_save(frm) {
        console.log('ToDo saved', frm.doc);
    }
});