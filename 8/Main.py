# student_info_system_gui.py
import customtkinter as ctk
from tkinter import messagebox, ttk
import sqlite3
from datetime import datetime
import customtkinter as ctk
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
# --------------------------- Configuration ---------------------------
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# --------------------------- Database Functions ---------------------------
def get_connection():
    return sqlite3.connect("student_info_system.db")

# --------------------------- Login Window ---------------------------
class LoginWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Student Information System - Login")
        self.geometry("500x400")

        self.label = ctk.CTkLabel(self, text="Admin Login", font=("Arial", 24))
        self.label.pack(pady=20)

        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username")
        self.username_entry.pack(pady=10)
        self.username_entry.insert(0, "admin")

        self.password_entry = ctk.CTkEntry(self, placeholder_text="Password", show="*")
        self.password_entry.pack(pady=10)
        self.password_entry.insert(0, "admin")

        self.login_btn = ctk.CTkButton(self, text="Login", command=self.login)
        self.login_btn.pack(pady=20)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM admin WHERE username=? AND password=?", (username, password))
        if cur.fetchone():
            self.destroy()
            MainDashboard()
        else:
            messagebox.showerror("Login Failed", "Invalid Username or Password")
        conn.close()

# --------------------------- Main Dashboard ---------------------------
class MainDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Student Information System - Dashboard")
        self.geometry("1000x700")

        self.label = ctk.CTkLabel(self, text="Admin Dashboard", font=("Arial", 26))
        self.label.pack(pady=10)

        self.menu_frame = ctk.CTkFrame(self)
        self.menu_frame.pack(pady=20)

        buttons = [
            ("Add Student", self.open_add_student),
            ("View Students", self.view_students),
            ("Add Fees", self.open_add_fees),
            ("View Fees", self.view_fees),
            ("Add Marks", self.open_add_marks),
            ("View Marks", self.view_marks),
            ("Add Attendance", self.open_add_attendance),
            ("View Attendance", self.view_attendance),
        ]

        for text, cmd in buttons:
            btn = ctk.CTkButton(self.menu_frame, text=text, width=200, command=cmd)
            btn.pack(pady=5)

        self.mainloop()

    def open_add_student(self):
        AddStudentForm()

    def view_students(self):
        ViewDataWindow("SELECT * FROM students", [
            "ID", "Username", "Password", "Phone", "Email", "Gender", "Address", "State", "City", "Education", "Branch",
            "Year"])

    def open_add_fees(self):
        AddFeesForm()

    def view_fees(self):
        ViewDataWindow("SELECT * FROM fees", [
            "Bill No", "Student ID", "Education", "Branch", "Year",
            "Total Fees", "Paid Fees", "Balance Fees", "Date"])

    def open_add_marks(self):
        AddMarksForm()

    def view_marks(self):
        ViewDataWindow("SELECT * FROM marks", [
            "Student ID", "Education", "Branch", "Year", "Total Marks", "Marks Obtained", "%"])

    def open_add_attendance(self):
        AddAttendanceForm()

    def view_attendance(self):
        ViewDataWindow("SELECT * FROM attendance", [
            "Student ID", "Education", "Branch", "Year", "Month-Year","Year-Int",
            "Total Days", "Present Days", "%"])

# --------------------------- Add Student ---------------------------
# class AddStudentForm(ctk.CTkToplevel):
#     def __init__(self):
#         super().__init__()
#         self.title("Add Student")
#         self.geometry("600x700")

#         fields = ["Student ID", "Username", "Password", "Phone", "Email", "Gender",
#                   "Address", "State", "City"]
#         self.entries = {}
#         for field in fields:
#             label = ctk.CTkLabel(self, text=field)
#             label.pack(pady=5)
#             entry = ctk.CTkEntry(self)
#             entry.pack(pady=5)
#             self.entries[field] = entry

#         self.education = ctk.CTkOptionMenu(self, values=["B.Tech", "M.Tech", "MCA", "MBA", "B.Pharma", "M.Pharma"])
#         self.branch = ctk.CTkOptionMenu(self, values=["CSE", "ECE", "IT", "CSD", "EEE", "MACH", "CIVIL", "Other"])
#         self.year = ctk.CTkOptionMenu(self, values=["1st", "2nd", "3rd", "4th"])

#         ctk.CTkLabel(self, text="Education").pack(pady=5)
#         self.education.pack(pady=5)
#         ctk.CTkLabel(self, text="Branch").pack(pady=5)
#         self.branch.pack(pady=5)
#         ctk.CTkLabel(self, text="Year").pack(pady=5)
#         self.year.pack(pady=5)

#         submit_btn = ctk.CTkButton(self, text="Add Student", command=self.submit)
#         submit_btn.pack(pady=20)

#     def submit(self):
#         data = [self.entries[field].get() for field in self.entries]
#         data.extend([self.education.get(), self.branch.get(), self.year.get()])
#         conn = get_connection()
#         cursor = conn.cursor()
#         cursor.execute('''INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', tuple(data))
#         conn.commit()
#         conn.close()
#         messagebox.showinfo("Success", "Student added successfully")
#         self.destroy()

class AddStudentForm(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Add Student")
        self.geometry("600x700")

        form_frame = ctk.CTkFrame(self)
        form_frame.pack(pady=20, padx=20, fill="both", expand=True)

        fields = ["Student ID", "Username", "Password", "Phone", "Email", "Gender",
                  "Address", "State", "City"]
        self.entries = {}

        # Place fields using grid
        for i, field in enumerate(fields):
            label = ctk.CTkLabel(form_frame, text=field)
            label.grid(row=i, column=0, padx=10, pady=5, sticky="e")
            entry = ctk.CTkEntry(form_frame)
            entry.grid(row=i, column=1, padx=10, pady=5, sticky="w")
            self.entries[field] = entry

        # Dropdowns
        edu_row = len(fields)
        ctk.CTkLabel(form_frame, text="Education").grid(row=edu_row, column=0, padx=10, pady=5, sticky="e")
        self.education = ctk.CTkOptionMenu(form_frame, values=["B.Tech", "M.Tech", "MCA", "MBA", "B.Pharma", "M.Pharma"])
        self.education.grid(row=edu_row, column=1, padx=10, pady=5, sticky="w")

        ctk.CTkLabel(form_frame, text="Branch").grid(row=edu_row+1, column=0, padx=10, pady=5, sticky="e")
        self.branch = ctk.CTkOptionMenu(form_frame, values=["CSE", "ECE", "IT", "CSD", "EEE", "MACH", "CIVIL", "Other"])
        self.branch.grid(row=edu_row+1, column=1, padx=10, pady=5, sticky="w")

        ctk.CTkLabel(form_frame, text="Year").grid(row=edu_row+2, column=0, padx=10, pady=5, sticky="e")
        self.year = ctk.CTkOptionMenu(form_frame, values=["1st", "2nd", "3rd", "4th"])
        self.year.grid(row=edu_row+2, column=1, padx=10, pady=5, sticky="w")

        # Submit Button
        submit_btn = ctk.CTkButton(form_frame, text="Add Student", command=self.submit)
        submit_btn.grid(row=edu_row+3, column=0, columnspan=2, pady=20)

    def submit(self):
        data = [self.entries[field].get() for field in self.entries]
        data.extend([self.education.get(), self.branch.get(), self.year.get()])
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('''INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', tuple(data))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "Student added successfully")
        self.destroy()


# --------------------------- View Data Window ---------------------------
class ViewDataWindow(ctk.CTkToplevel):
    def __init__(self, query, columns):
        super().__init__()
        self.title("View Data")
        self.geometry("1000x500")

        tree = ttk.Treeview(self, columns=columns, show="headings")
        style = ttk.Style(self)
        style.configure("Treeview", background="black", foreground="white", fieldbackground="black")

        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=100)

        conn = get_connection()
        cur = conn.cursor()
        cur.execute(query)
        for row in cur.fetchall():
            tree.insert("", "end", values=row)
        conn.close()

        tree.pack(expand=True, fill="both")



class AddFeesForm(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Add Fees")
        self.geometry("800x600")
        self.configure(fg_color="black")

        tk.Label(self, text="Add Fees", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

        frame = ctk.CTkFrame(self)
        frame.pack(pady=10, padx=20, fill="both", expand=True)

        self.bill_no = ctk.CTkEntry(frame, placeholder_text="Bill No")
        self.bill_no.pack(pady=5)
        
        
        conn = get_connection()
        cursor = conn.cursor()
        # Student ID dropdown from DB
        cursor.execute("SELECT student_id FROM students")
        students = [row[0] for row in cursor.fetchall()]
        self.student_id = ctk.CTkComboBox(frame, values=students)
        self.student_id.pack(pady=5)

        self.education = ctk.CTkComboBox(frame, values=["B.tech","M.tech","MCA","MBA","B.Pharma","M.Pharma"])
        self.education.pack(pady=5)

        self.branch = ctk.CTkComboBox(frame, values=["CSE","ECE","IT","CSD","EEE","MACH","CIVL","Other"])
        self.branch.pack(pady=5)

        self.year = ctk.CTkComboBox(frame, values=["1st","2nd","3rd","4th"])
        self.year.pack(pady=5)

        self.total_fees = ctk.CTkEntry(frame, placeholder_text="Total Fees")
        self.total_fees.pack(pady=5)

        self.paid_fees = ctk.CTkEntry(frame, placeholder_text="Paid Fees")
        self.paid_fees.pack(pady=5)

        submit_btn = ctk.CTkButton(frame, text="Add Fees", command=self.submit)
        submit_btn.pack(pady=10)

    def submit(self):
        try:
            total = float(self.total_fees.get())
            paid = float(self.paid_fees.get())
            balance = total - paid
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            news="",now
            conn = get_connection()
            cursor = conn.cursor()
            sqlqu = "INSERT INTO fees ('bill_no','student_id','education', 'branch', 'year','total_fees', 'paid_fees', 'balance_fees', 'paid_date_time') VALUES (",self.bill_no.get(),",",self.student_id.get(),",", self.education.get(),",", self.branch.get(),",", self.year.get(),",",  total,",",  paid,",",  balance,",",  news,")"
#     'BILL001',
#     'STU123',
#     'Undergraduate',
#     'Computer Science',
#     '3',
#     50000.00,
#     30000.00,
#     20000.00,
#     '2025-05-05 10:30:00'
# )
            # cursor.execute('''INSERT INTO fees VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            #                (self.bill_no.get(), self.student_id.get(), self.education.get(), self.branch.get(), self.year.get(), total, paid, balance, news))
            # conn.commit()
            cursor.execute(sqlqu)
            conn.commit()
            
            messagebox.showinfo("Success", "Fees added successfully")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

# class ViewFeesForm(ctk.CTkToplevel):
#     def __init__(self):
#         super().__init__()
#         self.title("View Fees")
#         self.geometry("1000x600")
#         self.configure(fg_color="black")

#         tk.Label(self, text="View Fees", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

#         columns = ("bill_no", "student_id", "education", "branch", "year", "total_fees", "paid_fees", "balance_fees", "paid_date")
#         tree = ttk.Treeview(self, columns=columns, show="headings")
#         for col in columns:
#             tree.heading(col, text=col.replace("_", " ").title())
#             tree.column(col, anchor="center")
#         tree.pack(expand=True, fill="both")
#         conn = get_connection()
#         cursor = conn.cursor()

#         cursor.execute("SELECT * FROM fees")
#         for row in cursor.fetchall():
#             tree.insert("", "end", values=row)

#         style = ttk.Style()
#         style.configure("Treeview", background="black", foreground="white", fieldbackground="black")
#         style.map("Treeview", background=[('selected', 'blue')])



class AddFeesForm(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Add Fees")
        self.geometry("800x600")
        self.configure(fg_color="black")

        tk.Label(self, text="Add Fees", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

        frame = ctk.CTkFrame(self)
        frame.pack(pady=10, padx=20, fill="both", expand=True)

        self.bill_no = ctk.CTkEntry(frame, placeholder_text="Bill No")
        self.bill_no.pack(pady=5)
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT student_id FROM students")
        students = [row[0] for row in cursor.fetchall()]
        self.student_id = ctk.CTkComboBox(frame, values=students)
        self.student_id.pack(pady=5)

        self.education = ctk.CTkComboBox(frame, values=["B.tech","M.tech","MCA","MBA","B.Pharma","M.Pharma"])
        self.education.pack(pady=5)

        self.branch = ctk.CTkComboBox(frame, values=["CSE","ECE","IT","CSD","EEE","MACH","CIVL","Other"])
        self.branch.pack(pady=5)

        self.year = ctk.CTkComboBox(frame, values=["1st","2nd","3rd","4th"])
        self.year.pack(pady=5)

        self.total_fees = ctk.CTkEntry(frame, placeholder_text="Total Fees")
        self.total_fees.pack(pady=5)

        self.paid_fees = ctk.CTkEntry(frame, placeholder_text="Paid Fees")
        self.paid_fees.pack(pady=5)

        submit_btn = ctk.CTkButton(frame, text="Add Fees", command=self.submit)
        submit_btn.pack(pady=10)

    def submit(self):
        try:
            total = float(self.total_fees.get())
            paid = float(self.paid_fees.get())
            balance = total - paid
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute('''INSERT INTO fees (bill_no, student_id, education, branch, year, total_fees, paid_fees, balance_fees, paid_date_time)
                              VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                           (self.bill_no.get(), self.student_id.get(), self.education.get(),
                            self.branch.get(), self.year.get(), total, paid, balance, now))
            conn.commit()
            messagebox.showinfo("Success", "Fees added successfully")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

class ViewFeesForm(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("View Fees")
        self.geometry("1000x600")
        self.configure(fg_color="black")
        conn = get_connection()
        cursor = conn.cursor()

        tk.Label(self, text="View Fees", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

        columns = ("bill_no", "student_id", "education", "branch", "year", "total_fees", "paid_fees", "balance_fees", "paid_date")
        self.tree = ttk.Treeview(self, columns=columns, show="headings")
        for col in columns:
            self.tree.heading(col, text=col.replace("_", " ").title())
            self.tree.column(col, anchor="center")
        self.tree.pack(expand=True, fill="both")

        cursor.execute("SELECT * FROM fees")
        for row in cursor.fetchall():
            self.tree.insert("", "end", values=row)

        style = ttk.Style()
        style.configure("Treeview", background="black", foreground="white", fieldbackground="black")
        style.map("Treeview", background=[('selected', 'blue')])

        btn = ctk.CTkButton(self, text="Generate Receipt", command=self.generate_receipt)
        btn.pack(pady=10)

    def generate_receipt(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a fee entry.")
            return
        data = self.tree.item(selected, 'values')
        GenerateReceiptForm(data)

class GenerateReceiptForm(ctk.CTkToplevel):
    def __init__(self, fee_data):
        super().__init__()
        self.title("Fee Receipt")
        self.geometry("500x600")
        self.configure(fg_color="black")
        conn = get_connection()
        cursor = conn.cursor()

        tk.Label(self, text="Student Fee Receipt", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

        text = tk.Text(self, bg="white", fg="black", font=("Courier", 12))
        text.pack(fill="both", expand=True, padx=20, pady=10)

        bill_no, student_id, edu, branch, year, total, paid, balance, date = fee_data
        content = f"""
        ----------------------------
              Fee Receipt
        ----------------------------
        Bill No     : {bill_no}
        Student ID  : {student_id}
        Education   : {edu}
        Branch      : {branch}
        Year        : {year}

        Total Fees  : ₹{total}
        Paid Fees   : ₹{paid}
        Balance     : ₹{balance}
        Paid Date   : {date}
        ----------------------------
        Thank you for your payment!
        ----------------------------
        """
        text.insert("1.0", content)
        text.config(state="disabled")

class AddMarksForm(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Add Marks")
        self.geometry("800x600")
        self.configure(fg_color="black")
        conn = get_connection()
        cursor = conn.cursor()

        tk.Label(self, text="Add Marks", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

        frame = ctk.CTkFrame(self)
        frame.pack(pady=10, padx=20, fill="both", expand=True)

        cursor.execute("SELECT student_id FROM students")
        students = [row[0] for row in cursor.fetchall()]
        self.student_id = ctk.CTkComboBox(frame, values=students)
        self.student_id.pack(pady=5)

        self.education = ctk.CTkComboBox(frame, values=["B.tech","M.tech","MCA","MBA","B.Pharma","M.Pharma"])
        self.education.pack(pady=5)

        self.branch = ctk.CTkComboBox(frame, values=["CSE","ECE","IT","CSD","EEE","MACH","CIVL","Other"])
        self.branch.pack(pady=5)

        self.year = ctk.CTkComboBox(frame, values=["1st","2nd","3rd","4th"])
        self.year.pack(pady=5)

        self.total_marks = ctk.CTkEntry(frame, placeholder_text="Total Marks")
        self.total_marks.pack(pady=5)

        self.student_marks = ctk.CTkEntry(frame, placeholder_text="Student Marks")
        self.student_marks.pack(pady=5)

        submit_btn = ctk.CTkButton(frame, text="Add Marks", command=self.submit)
        submit_btn.pack(pady=10)

    def submit(self):
        try:
            total = int(self.total_marks.get())
            scored = int(self.student_marks.get())
            percentage = round((scored / total) * 100, 2)
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute('''INSERT INTO marks (student_id, education, branch, year, total_marks, student_marks, percentage)
                              VALUES (?, ?, ?, ?, ?, ?, ?)''',
                           (self.student_id.get(), self.education.get(), self.branch.get(), self.year.get(),
                            total, scored, percentage))
            conn.commit()
            messagebox.showinfo("Success", "Marks added successfully")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")

# class ViewMarksForm(ctk.CTkToplevel):
#     def __init__(self):
#         super().__init__()
#         self.title("View Marks")
#         self.geometry("1000x600")
#         self.configure(fg_color="black")

#         tk.Label(self, text="View Marks", font=("Arial", 20), bg="black", fg="white").pack(pady=10)

#         columns = ("student_id", "education", "branch", "year", "total_marks", "student_marks", "percentage")
#         tree = ttk.Treeview(self, columns=columns, show="headings")
#         for col in columns:
#             tree.heading(col, text=col.replace("_", " ").title())
#             tree.column(col, anchor="center")
#         tree.pack(expand=True, fill="both")
#         conn = get_connection()
#         cursor = conn.cursor()

#         cursor.execute("SELECT * FROM marks")
#         for row in cursor.fetchall():
#             tree.insert("", "end", values=row)

#         style = ttk.Style()
#         style.configure("Treeview", background="black", foreground="white", fieldbackground="black")
#         style.map("Treeview", background=[('selected', 'blue')])



# class AddAttendanceForm(ctk.CTkToplevel):
#     def __init__(self):
#         super().__init__()
#         self.title("Add Attendance")
#         self.geometry("800x600")
#         self.configure(fg_color="black")

#         tk.Label(self, text="Add Attendance", font=("Arial", 20), bg="black", fg="white").pack(pady=10)
#         frame = ctk.CTkFrame(self)
#         frame.pack(pady=10, padx=20, fill="both", expand=True)
#         conn = get_connection()
#         cursor = conn.cursor()

#         cursor.execute("SELECT student_id FROM students")
#         students = [row[0] for row in cursor.fetchall()]
#         self.student_id = ctk.CTkComboBox(frame, values=students)
#         self.student_id.pack(pady=5)

#         self.education = ctk.CTkComboBox(frame, values=["B.tech","M.tech","MCA","MBA","B.Pharma","M.Pharma"])
#         self.education.pack(pady=5)

#         self.branch = ctk.CTkComboBox(frame, values=["CSE","ECE","IT","CSD","EEE","MACH","CIVL","Other"])
#         self.branch.pack(pady=5)

#         self.year = ctk.CTkComboBox(frame, values=["1st","2nd","3rd","4th"])
#         self.year.pack(pady=5)

#         self.status = ctk.CTkComboBox(frame, values=["Present", "Absent"])
#         self.status.pack(pady=5)

#         submit_btn = ctk.CTkButton(frame, text="Submit Attendance", command=self.submit)
#         submit_btn.pack(pady=10)

#     def submit(self):
#         try:
#             conn = get_connection()
#             cursor = conn.cursor()
#             attendance_date = datetime.now().strftime("%Y-%m-%d")
#             cursor.execute('''INSERT INTO attendance (student_id, education, branch, year, attendance_date, status)
#                               VALUES (?, ?, ?, ?, ?, ?)''',
#                            (self.student_id.get(), self.education.get(), self.branch.get(), self.year.get(),
#                             attendance_date, self.status.get()))
#             conn.commit()
#             messagebox.showinfo("Success", "Attendance added successfully")
#             self.destroy()
#         except Exception as e:
#             messagebox.showerror("Error", f"Error: {e}")

class AddAttendanceForm(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()
        self.title("Add Attendance")
        self.geometry("800x600")
        self.configure(fg_color="black")

        tk.Label(self, text="Add Attendance", font=("Arial", 20), bg="black", fg="white").pack(pady=10)
        frame = ctk.CTkFrame(self)
        frame.pack(pady=10, padx=20, fill="both", expand=True)
        conn = get_connection()
        cursor = conn.cursor()
        # Student ID dropdown
        cursor.execute("SELECT student_id FROM students")
        students = [row[0] for row in cursor.fetchall()]
        self.student_id = ctk.CTkComboBox(frame, values=students, width=300)
        self.student_id.pack(pady=5)

        # Dropdowns
        self.education = ctk.CTkComboBox(frame, values=["B.tech","M.tech","MCA","MBA","B.Pharma","M.Pharma"])
        self.education.pack(pady=5)

        self.branch = ctk.CTkComboBox(frame, values=["CSE","ECE","IT","CSD","EEE","MACH","CIVL","Other"])
        self.branch.pack(pady=5)

        self.year = ctk.CTkComboBox(frame, values=["1st","2nd","3rd","4th"])
        self.year.pack(pady=5)

        # Month and Year
        self.month = ctk.CTkComboBox(frame, values=["January","February","March","April","May","June","July","August","September","October","November","December"])
        self.month.pack(pady=5)

        self.year_int = ctk.CTkEntry(frame, placeholder_text="Enter Year (e.g., 2025)")
        self.year_int.pack(pady=5)

        # Total working and present days
        self.total_days = ctk.CTkEntry(frame, placeholder_text="Total Working Days")
        self.total_days.pack(pady=5)

        self.present_days = ctk.CTkEntry(frame, placeholder_text="Presented Days")
        self.present_days.pack(pady=5)

        submit_btn = ctk.CTkButton(frame, text="Submit Attendance", command=self.submit)
        submit_btn.pack(pady=10)

    def submit(self):
        try:
            total = int(self.total_days.get())
            present = int(self.present_days.get())
            if total == 0:
                raise ValueError("Total working days cannot be zero.")
            percentage = round((present / total) * 100, 2)
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute('''INSERT INTO attendance (
                                student_id, education, branch, year, month_year, year_int,
                                total_days, present_days, percentage)
                              VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)''',
                           (self.student_id.get(), self.education.get(), self.branch.get(), self.year.get(),
                            self.month.get(), int(self.year_int.get()), total, present, percentage))
            conn.commit()
            messagebox.showinfo("Success", "Attendance recorded successfully!")
            self.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Error: {e}")


# --------------------------- Launch Application ---------------------------
if __name__ == "__main__":
    LoginWindow().mainloop()
