import tkinter as tk
from tkinter import ttk

def main():
    # Create main window
    root = tk.Tk()
    root.title("Employee Registration System")
    root.geometry("900x550")
    root.configure(bg='white')

    # Left sidebar frame
    sidebar = tk.Frame(root, bg='#1a3c91', width=180)
    sidebar.pack(side='left', fill='y')

    # Sidebar buttons
    btn_dashboard = tk.Button(sidebar, text="\u2302  Dashboard", fg='white', bg='#1a3c91',
                              bd=0, font=('Arial', 11, 'bold'), anchor='w')
    btn_dashboard.pack(fill='x', pady=(20,10), padx=20)

    btn_employees = tk.Button(sidebar, text="\u263A  Employees", fg='white', bg='#1a3c91',
                              bd=0, font=('Arial', 11, 'bold'), anchor='w')
    btn_employees.pack(fill='x', pady=10, padx=20)

    btn_departments = tk.Button(sidebar, text="\u1F4C1  Departments", fg='white', bg='#1a3c91',
                                bd=0, font=('Arial', 11, 'bold'), anchor='w')
    btn_departments.pack(fill='x', pady=10, padx=20)

    btn_settings = tk.Button(sidebar, text="\u2699  Settings", fg='white', bg='#1a3c91',
                             bd=0, font=('Arial', 11, 'bold'), anchor='w')
    btn_settings.pack(fill='x', pady=10, padx=20)

    # Top header bar
    header = tk.Frame(root, bg='#1565C0', height=50)
    header.pack(side='top', fill='x')

    header_label = tk.Label(header, text="Employee Registration System", bg='#1565C0',
                            fg='white', font=('Arial', 16, 'bold'))
    header_label.pack(pady=12)

    # Main content frame
    content = tk.Frame(root, bg='white')
    content.pack(expand=True, fill='both', padx=15, pady=15)

    # --- Personal Information Frame ---
    personal_frame = tk.LabelFrame(content, text="Personal Information",
                                   font=('Arial', 10, 'bold'), padx=10, pady=10)
    personal_frame.pack(fill='x', pady=5)

    # Full Name
    tk.Label(personal_frame, text="Full Name:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', padx=5, pady=5)
    entry_fullname = tk.Entry(personal_frame, width=60)
    entry_fullname.grid(row=0, column=1, sticky='w', padx=5, pady=5, columnspan=3)

    # Gender
    tk.Label(personal_frame, text="Gender:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', padx=5, pady=5)
    gender_var = tk.StringVar(value="Male")
    rb_male = tk.Radiobutton(personal_frame, text="Male", variable=gender_var, value="Male")
    rb_male.grid(row=1, column=1, sticky='w', padx=5, pady=5)
    rb_female = tk.Radiobutton(personal_frame, text="Female", variable=gender_var, value="Female")
    rb_female.grid(row=1, column=2, sticky='w', padx=5, pady=5)

    # Age
    tk.Label(personal_frame, text="Age:", font=('Arial', 10)).grid(row=3, column=0, sticky='w', padx=5, pady=5)
    entry_age = tk.Entry(personal_frame, width=10)
    entry_age.grid(row=3, column=1, sticky='w', padx=5, pady=5)

    # --- Job Details Frame ---
    job_frame = tk.LabelFrame(content, text="Job Details",
                              font=('Arial', 10, 'bold'), padx=10, pady=10)
    job_frame.pack(fill='x', pady=10)

    # Department
    tk.Label(job_frame, text="Department:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', padx=5, pady=5)
    combo_department = ttk.Combobox(job_frame, width=57, values=["HR", "IT", "Sales", "Marketing"])
    combo_department.grid(row=0, column=1, sticky='w', padx=5, pady=5)

    # Position
    tk.Label(job_frame, text="Position:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', padx=5, pady=5)
    entry_position = tk.Entry(job_frame, width=60)
    entry_position.grid(row=1, column=1, sticky='w', padx=5, pady=5)

    # Skills checkboxes
    tk.Label(job_frame, text="Skills:", font=('Arial', 10)).grid(row=2, column=0, sticky='nw', padx=5, pady=5)
    skill_python_var = tk.IntVar()
    skill_excel_var = tk.IntVar()
    skill_leadership_var = tk.IntVar()
    skill_design_var = tk.IntVar()

    chk_python = tk.Checkbutton(job_frame, text="Python", variable=skill_python_var)
    chk_python.grid(row=2, column=1, sticky='w', padx=5, pady=2)
    chk_excel = tk.Checkbutton(job_frame, text="Excel", variable=skill_excel_var)
    chk_excel.grid(row=2, column=1, sticky='w', padx=100, pady=2)
    chk_leadership = tk.Checkbutton(job_frame, text="Leadership", variable=skill_leadership_var)
    chk_leadership.grid(row=3, column=1, sticky='w', padx=5, pady=2)
    chk_design = tk.Checkbutton(job_frame, text="Design", variable=skill_design_var)
    chk_design.grid(row=3, column=1, sticky='w', padx=100, pady=2)

    # --- Contact Information Frame ---
    contact_frame = tk.LabelFrame(content, text="Contact Information",
                                  font=('Arial', 10, 'bold'), padx=10, pady=10)
    contact_frame.pack(fill='x', pady=10)

    # Email
    tk.Label(contact_frame, text="Email:", font=('Arial', 10)).grid(row=0, column=0, sticky='w', padx=5, pady=5)
    entry_email = tk.Entry(contact_frame, width=60)
    entry_email.grid(row=0, column=1, sticky='w', padx=5, pady=5)

    # Phone
    tk.Label(contact_frame, text="Phone:", font=('Arial', 10)).grid(row=1, column=0, sticky='w', padx=5, pady=5)
    entry_phone = tk.Entry(contact_frame, width=60)
    entry_phone.grid(row=1, column=1, sticky='w', padx=5, pady=5)

    # Remarks
    tk.Label(contact_frame, text="Remarks:", font=('Arial', 10)).grid(row=2, column=0, sticky='nw', padx=5, pady=5)
    text_remarks = tk.Text(contact_frame, width=45, height=4)
    text_remarks.grid(row=2, column=1, sticky='w', padx=5, pady=5)

    root.mainloop()

if __name__ == "__main__":
    main()
