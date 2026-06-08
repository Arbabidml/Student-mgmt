import frappe

def execute():
    frappe.db.sql("""INSERT INTO `tabCourse` (name, course_name, duration, seats) VALUES
        ('Data Science', 'Data Science', '6 Months', 30),
        ('Web Development', 'Web Development', '4 Months', 25),
        ('Machine Learning', 'Machine Learning', '5 Months', 20),
        ('Cyber Security', 'Cyber Security', '3 Months', 35),
        ('Cloud Computing', 'Cloud Computing', '4 Months', 40)
    """)
    frappe.db.commit()