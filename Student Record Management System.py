import tkinter as tk
from tkinter import messagebox
from datetime import datetime

class Student:
    
    def __init__(self, reg_no, name, marks):
        self.reg_no = reg_no
        self.name = name
        self.marks = marks  # List of 3 subject marks

    def calculate_percentage(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
        """Determines grade based on calculated percentage."""
        pct = self.calculate_percentage()
        if pct >= 90:
            return "A+"
        elif pct >= 75:
            return "A"
        elif pct >= 60:
            return "B"
        elif pct >= 40:
            return "C"
        else:
            return "Fail"

    def get_details(self):
        """Returns a formatted string of student details."""
        pct = self.calculate_percentage()
        grade = self.calculate_grade()
        return (
            f"\nType: Regular Student"
            
            f"\nReg No: {self.reg_no}"
            
            f"\nName: {self.name}"
            
            f"\nMarks: {self.marks}"
            
            f"\nPercentage: {pct:.2f}%"
            
            f"\nGrade: {grade}"
        )


class ScholarStudent(Student):
    def __init__(self, reg_no, name, marks, bonus_points=5.0):
        super().__init__(reg_no, name, marks)
        self.bonus_points = bonus_points

    def calculate_percentage(self):
        base_pct = super().calculate_percentage()
        return min(100.0, base_pct + self.bonus_points)

    def get_details(self):
        base_info = super().get_details().replace("Regular Student", "Scholar Student (+5% Bonus)")
        return base_info


class StudentRegister:

    def __init__(self):
        self.records = {}  
        self.history = []

    def add_student(self, student):
        if student.reg_no in self.records:
            return False, "Registration number already exists!"
        self.records[student.reg_no] = student
        return True, f"Student '{student.name}' added successfully."

    def search_student(self, reg_no):
        return self.records.get(reg_no, None)

    def update_marks(self, reg_no, new_marks):
        student = self.search_student(reg_no)
        if not student:
            return False, "Student not found!"
        student.marks = new_marks
        return True, f"Marks updated for {student.name}."
    
    def remove_student(self, reg_no):
        """Removes a registered student by registration number."""
        if reg_no not in self.records:
            return False, "Student not found!"
        removed_student = self.records.pop(reg_no)
        return True, f"Student '{removed_student.name}' (Reg: {reg_no}) removed successfully."
    
        removed_student = self.records.pop(reg_no)
        self.log_action("REMOVED", reg_no, removed_student.name)
        return True, f"Student '{removed_student.name}' (Reg: {reg_no}) permanently removed."




class StudentAppGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Management System")
        self.root.geometry("520x580")
        self.root.resizable(False, False)
        self.root.configure(bg="#65c9d4")

        self.register = StudentRegister()

        self.create_widgets()


    def create_widgets(self):

        tk.Label(self.root, text="Student Record Management System", font=("Segoe UI", 15, "bold","underline"), bg="#65c9d4").pack(pady=10)
        
    
        form_frame = tk.LabelFrame(self.root, text="Student Details & Marks", font=("Segoe UI", 10,"bold","underline"), padx=15, pady=10)
        form_frame.pack(fill="x", padx=20, pady=5)
        form_frame.configure(bg="#65c9d4")

        tk.Label(form_frame, text="Registration No:", font=("arial", 9,"bold","underline"), bg="#65c9d4").grid(row=0, column=0, sticky="w", pady=4)
        self.entry_reg = tk.Entry(form_frame, width=30)
        self.entry_reg.grid(row=0, column=1, pady=4)
    
        tk.Label(form_frame, text="Full Name:", font=("arial", 9,"bold","underline"), bg="#65c9d4").grid(row=1, column=0, sticky="w", pady=4)
        self.entry_name = tk.Entry(form_frame, width=30)
        self.entry_name.grid(row=1, column=1, pady=4)

        tk.Label(form_frame, text="Marks (3 subj, comma-sep):", font=("arial", 9,"bold","underline"), bg="#65c9d4").grid(row=2, column=0, sticky="w", pady=4)
        self.entry_marks = tk.Entry(form_frame, width=30)
        self.entry_marks.grid(row=2, column=1, pady=4)


        self.is_scholar_var = tk.BooleanVar()
        tk.Checkbutton(
            form_frame,
            text="Scholar Student (+5% Bonus)",
            variable=self.is_scholar_var
        ).grid(row=3, column=1, sticky="w", pady=4)
       



        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        btn_frame.configure(bg="#65c9d4")
        
        tk.Button(btn_frame, text="Add Student",font=("arial", 9,"bold"), width=15, bg="green", fg="white", command=self.handle_add).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Update Marks", font=("arial", 9,"bold"), width=15, bg="blue", fg="white", command=self.handle_update).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Remove Student", font=("arial", 9,"bold"), width=15, bg="red", fg="white", command=self.handle_remove).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Clear Fields", font=("arial", 9,"bold"), width=12, bg="gray", fg="white", command=self.clear_inputs).grid(row=0, column=3, padx=5)

    
        search_frame = tk.LabelFrame(self.root, text="Search Student Record", font=("Segoe UI", 10,"bold","underline"), padx=15, pady=10)
        search_frame.pack(fill="x", padx=20, pady=5)
        search_frame.configure(bg="#65c9d4")
        
        tk.Label(search_frame, text="Enter Reg No:", font=("arial", 9,"bold","underline"), bg="#65c9d4").grid(row=0, column=0, sticky="w")
        self.entry_search = tk.Entry(search_frame, width=22)
        self.entry_search.grid(row=0, column=1, padx=8)
        tk.Button(search_frame, text="Search", font=("Segoe UI", 9,"bold"), width=12, bg="#FF9800", fg="white", command=self.handle_search).grid(row=0, column=2)
        tk.Button(search_frame, text="View History", width=12, bg="#607D8B", fg="white", command=self.handle_history).grid(row=0, column=3, padx=4)

        output_frame = tk.LabelFrame(self.root, text="Student Report (Percentage & Grade)", font=("Segoe UI", 10,"bold","underline"), padx=15, pady=10)
        output_frame.pack(fill="both", expand=True, padx=20, pady=10)
        output_frame.configure(bg="#65c9d4")

        self.output_text = tk.Text(output_frame, height=8, width=55, font=("helvetica", 10), state="disabled", bg="#f4f4f4")
        self.output_text.pack()


    def parse_and_validate_marks(self, marks_str):
      
        parts = [p.strip() for p in marks_str.split(",") if p.strip() != ""]
        if len(parts) != 3:
            raise ValueError("Please enter exactly 3 marks separated by commas (e.g., 78, 85, 90).")

        marks = []
        for p in parts:
            val = float(p)  # Raises ValueError if text/symbols are entered
            if val < 0 or val > 100:
                raise ValueError("Each mark must be between 0 and 100.")
            marks.append(val)
        return marks

    def display_output(self, message):
       
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert(tk.END, message)
        self.output_text.config(state="disabled")

    def clear_inputs(self):
        self.entry_reg.delete(0, tk.END)
        self.entry_name.delete(0, tk.END)
        self.entry_marks.delete(0, tk.END)
        self.is_scholar_var.set(False)

    def handle_add(self):
        reg_no = self.entry_reg.get().strip()
        name = self.entry_name.get().strip()
        marks_raw = self.entry_marks.get().strip()

        if not reg_no or not name:
            messagebox.showwarning("Input Error", "Registration Number and Name cannot be empty.")
            return

        try:
            marks = self.parse_and_validate_marks(marks_raw)
        except ValueError as err:
            messagebox.showerror("Invalid Marks", str(err))
            return

       
        if self.is_scholar_var.get():
            student = ScholarStudent(reg_no, name, marks)
        else:
            student = Student(reg_no, name, marks)

        success, msg = self.register.add_student(student)
        if success:
            messagebox.showinfo("Success", msg)
            self.display_output(student.get_details())
            self.clear_inputs()
        else:
            messagebox.showerror("Duplicate Error", msg)

    def handle_search(self):
        reg_no = self.entry_search.get().strip()
        if not reg_no:
            messagebox.showwarning("Input Error", "Please enter a Registration Number to search.")
            return

        student = self.register.search_student(reg_no)
        if student:
            self.display_output(student.get_details())
        else:
            self.display_output(f"No student found with Registration No: {reg_no}")

    def handle_update(self):
        reg_no = self.entry_reg.get().strip()
        marks_raw = self.entry_marks.get().strip()

        if not reg_no:
            messagebox.showwarning("Input Error", "Enter the Registration Number of the student to update.")
            return

        try:
            new_marks = self.parse_and_validate_marks(marks_raw)
        except ValueError as err:
            messagebox.showerror("Invalid Marks", str(err))
            return

        success, msg = self.register.update_marks(reg_no, new_marks)
        if success:
            messagebox.showinfo("Updated", msg)
            updated_student = self.register.search_student(reg_no)
            self.display_output(updated_student.get_details())
            self.clear_inputs()
        else:
            messagebox.showerror("Not Found", msg)

    def handle_remove(self):
        reg_no = self.entry_reg.get().strip()
        if not reg_no:
            messagebox.showwarning("Input Error", "Enter the Registration Number of the student to remove.")
            return

        success, msg = self.register.remove_student(reg_no)
        if success:
            messagebox.showinfo("Removed", msg)
            self.clear_inputs()
        else:
            messagebox.showerror("Not Found", msg)

    def handle_history(self, header_note=""):
    
        active_list = [f"• {s.reg_no} - {s.name} ({s.calculate_grade()})" for s in self.register.records.values()]
        active_str = "\n".join(active_list) if active_list else "No active students registered."
        
        report = (
            f"{header_note}"
            f"=== ACTIVE REGISTERED STUDENTS ({len(self.register.records)}) ===\n"
            f"{active_str}\n"
            )
        self.display_output(report)

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentAppGUI(root)
    root.mainloop()
    
    
    
    
    
    
    