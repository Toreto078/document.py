import streamlit as st
from datetime import datetime
import pandas as pd


# 1. OOP BACKEND CLASSES (Preserved & Upgraded)
class Student:
    def __init__(self, reg_no, name, marks):
        self.reg_no = reg_no
        self.name = name
        self.marks = marks  

    def calculate_percentage(self):
        return sum(self.marks) / len(self.marks)

    def calculate_grade(self):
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

    def to_dict(self):
        return {
            "Reg No": self.reg_no,
            "Name": self.name,
            "Type": "Regular",
            "CA1101 (Computer Applications)": self.marks[0],
            "HU1101 (English)": self.marks[1],
            "MA1103 (Maths)": self.marks[2],
            "Percentage": round(self.calculate_percentage(), 2),
            "Grade": self.calculate_grade(),
        }


class ScholarStudent(Student):
    def __init__(self, reg_no, name, marks, bonus_points=5.0):
        super().__init__(reg_no, name, marks)
        self.bonus_points = bonus_points

    def calculate_percentage(self):
        base_pct = super().calculate_percentage()
        return min(100.0, base_pct + self.bonus_points)

    def to_dict(self):
        data = super().to_dict()
        data["Type"] = "Scholar (+5%)"
        return data


class StudentRegister:
    def __init__(self):
        self.records = {}
        self.history = []

    def log_action(self, action, reg_no, name):
      time = datetime.now().strftime("%H:%M:%S")
      self.history.append(f"{time} - {action}: {name} ({reg_no})")
    
    
    def add_student(self, student):
     if student.reg_no in self.records:
        return False, "Student already exists!"
     self.records[student.reg_no] = student
     self.log_action("ADDED", student.reg_no, student.name)
     return True, "Student added!"

    def search_student(self, reg_no):
      return self.records.get(reg_no)

    def update_marks(self, reg_no, new_marks):
      if reg_no not in self.records:
        return False, "Student not found!"
      student = self.records[reg_no]
      student.marks = new_marks
      self.log_action("UPDATED", reg_no, student.name)
      return True, "Marks updated!"

    def remove_student(self, reg_no):
      if reg_no not in self.records:
        return False, "Student not found!"
      student = self.records.pop(reg_no)
      self.log_action("REMOVED", reg_no, student.name)
      return True, "Student removed!"

# 2. STREAMLIT PAGE CONFIG & SESSION STATE
st.set_page_config(page_title="Student Record and Management Hub  ", page_icon="👨‍🎓", layout="wide")

# Initialize persistent register in session_state
if "register" not in st.session_state:
    st.session_state.register = StudentRegister()

register = st.session_state.register


def parse_and_validate_marks(marks_str):
    parts = [p.strip() for p in marks_str.split(",") if p.strip() != ""]
    if len(parts) != 3:
        raise ValueError("Please enter exactly 3 marks separated by commas (e.g., 78, 85, 90).")
    marks = []
    for p in parts:
        val = float(p)
        if val < 0 or val > 100:
            raise ValueError("Each mark must be between 0 and 100.")
        marks.append(val)
    return marks


# 3. HEADER & LIVE DASHBOARD METRICS
title_col, logo_col = st.columns([7, 1])

with title_col:
    st.title("🎓 STUDENT RECORD MANAGEMENT SYSTEM")

with logo_col:
    st.image("LOGO FINAL.png", width = 200)  
total_students = len(register.records)
scholar_count = sum(1 for s in register.records.values() if type(s).__name__ == "ScholarStudent")
avg_pct = (
    sum(s.calculate_percentage() for s in register.records.values()) / total_students
    if total_students > 0
    else 0.0
)

col1, col2, col3 = st.columns(3)
col1.metric("Total Registered Students", total_students)
col2.metric("Scholar Students (+5%)", scholar_count)
col3.metric("Class Average", f"{avg_pct:.2f}%")

st.divider()

# 4. INTERACTIVE TABS FOR ALL OPERATIONS
tab_add, tab_manage, tab_directory = st.tabs(
    ["➕ Add Student", "🔍 Search / Update / Remove", "📊 All Records & Activity Log"]
)

# --- TAB 1: ADD STUDENT ---
with tab_add:
    st.subheader("Register a New Student")
    with st.form("add_student_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        reg_no = c1.text_input("Registration Number", placeholder="e.g., REG101")
        name = c2.text_input("Full Name", placeholder="e.g., Aarav Sharma")
        marks_raw = st.text_input("Marks (3 subjects, comma-separated)", placeholder="e.g., 85, 90, 88")
        is_scholar = st.checkbox("Scholar Student (+5% Bonus)")

        submitted = st.form_submit_button("Add Student", type="primary", use_container_width=True)

        if submitted:
            if not reg_no.strip() or not name.strip():
                st.warning("Registration Number and Name cannot be empty.")
            else:
                try:
                    marks = parse_and_validate_marks(marks_raw)
                    student = (
                        ScholarStudent(reg_no.strip(), name.strip(), marks)
                        if is_scholar
                        else Student(reg_no.strip(), name.strip(), marks)
                    )
                    success, msg = register.add_student(student)
                    if success:
                        st.success(msg)
                        st.rerun()
                    else:
                        st.error(msg)
                except ValueError as err:
                    st.error(str(err))

# --- TAB 2: SEARCH, UPDATE & REMOVE ---
with tab_manage:
    st.subheader("Find or Modify a Student Record")
    search_reg = st.text_input("Enter Registration Number", placeholder="e.g., REG101").strip()

    if search_reg:
        student = register.search_student(search_reg)
        if student:
            with st.container(border=True):
                st.markdown(f"### {student.name} (`{student.reg_no}`)")
                is_scholar_student = type(student).__name__ == "ScholarStudent"
                badge = "🌟 Scholar Student (+5% Bonus)" if is_scholar_student else "📘 Regular Student"
                st.write(f"**Category:** {badge}")

                m1, m2, m3 = st.columns(3)
                m1.metric("Marks", f"{student.marks[0]}, {student.marks[1]}, {student.marks[2]}")
                m2.metric("Percentage", f"{student.calculate_percentage():.2f}%")
                m3.metric("Grade", student.calculate_grade())

            st.markdown("#### Update Marks or Remove Student")
            col_upd, col_rem = st.columns([2, 1])

            with col_upd:
                new_marks_raw = st.text_input(
                    "New Marks (3 comma-separated values)",
                    value=", ".join(map(str, student.marks)),
                )
                if st.button("Update Marks", type="primary", use_container_width=True):
                    try:
                        new_marks = parse_and_validate_marks(new_marks_raw)
                        ok, msg = register.update_marks(search_reg, new_marks)
                        if ok:
                            st.success(msg)
                            st.rerun()
                    except ValueError as err:
                        st.error(str(err))

            with col_rem:
                st.write("")
                st.write("")
                if st.button("🗑️ Remove Student", type="secondary", use_container_width=True):
                    ok, msg = register.remove_student(search_reg)
                    if ok:
                        st.success(msg)
                        st.rerun()
        else:
            st.info(f"No student found with Registration No: **{search_reg}**")

# --- TAB 3: FULL DIRECTORY & LOGS ---
with tab_directory:
    st.subheader("Active Registered Students")
    if register.records:
        df = pd.DataFrame([s.to_dict() for s in register.records.values()])
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("No students registered yet. Head over to **Add Student** to get started!")

    st.divider()
    st.subheader("Recent Activity History")
    if register.history:
        for entry in register.history:
            st.markdown(f"- {entry}")
    else:
        st.caption("No actions logged yet.")