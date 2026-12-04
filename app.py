import streamlit as st
import pandas as pd

from database import (
    create_table,
    add_student,
    get_students,
    update_student,
    delete_student
)

# Initialize Database
create_table()

# Page Configuration
st.set_page_config(
    page_title="Student Record System",
    page_icon="🎓",
    layout="wide"
)

# Main Heading
st.title("🎓 Student Record Management System")

st.write(
    "Manage student records using Python, Streamlit and SQLite3."
)

st.divider()


# Sidebar Navigation
menu = st.sidebar.selectbox(
    "Select Operation",
    [
        "View Students",
        "Add Student",
        "Update Student",
        "Delete Student"
    ]
)


# ==========================================
# READ OPERATION
# ==========================================

if menu == "View Students":

    st.subheader("📋 All Student Records")

    students = get_students()

    if students:

        df = pd.DataFrame(
            students,
            columns=["ID", "Name", "Age", "Course", "Email"]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.success(f"Total Students: {len(students)}")

    else:
        st.info("No student records found.")


# ==========================================
# CREATE OPERATION
# ==========================================

elif menu == "Add Student":

    st.subheader("➕ Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        age = st.number_input(
            "Age",
            min_value=1,
            max_value=100,
            value=20,
            step=1
        )

        course = st.text_input("Course")

        email = st.text_input("Email Address")

        submit = st.form_submit_button(
            "Add Student",
            use_container_width=True
        )

        if submit:

            if name.strip() and course.strip() and email.strip():

                result = add_student(
                    name.strip(),
                    age,
                    course.strip(),
                    email.strip().lower()
                )

                if result:

                    st.success(
                        "🎉 Student added successfully!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "⚠️ Student already exists! "
                        "This email is already registered."
                    )

            else:

                st.error("Please fill all fields.")


# ==========================================
# UPDATE OPERATION
# ==========================================

elif menu == "Update Student":

    st.subheader("✏️ Update Student Details")

    students = get_students()

    if students:

        student_ids = [
            student[0] for student in students
        ]

        student_id = st.selectbox(
            "Select Student ID",
            student_ids
        )

        selected_student = next(
            student for student in students
            if student[0] == student_id
        )

        with st.form("update_student_form"):

            name = st.text_input(
                "Student Name",
                value=selected_student[1]
            )

            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=selected_student[2]
            )

            course = st.text_input(
                "Course",
                value=selected_student[3]
            )

            email = st.text_input(
                "Email Address",
                value=selected_student[4]
            )

            submit = st.form_submit_button(
                "Update Student",
                use_container_width=True
            )

            if submit:

                if name.strip() and course.strip() and email.strip():

                    result = update_student(
                        student_id,
                        name.strip(),
                        age,
                        course.strip(),
                        email.strip().lower()
                    )

                    if result:

                        st.success(
                            "Student updated successfully!"
                        )

                        st.rerun()

                    else:

                        st.error(
                            "This email is already registered "
                            "with another student."
                        )

                else:

                    st.error("Please fill all fields.")

    else:

        st.info("No students available to update.")


# ==========================================
# DELETE OPERATION
# ==========================================

elif menu == "Delete Student":

    st.subheader("🗑️ Delete Student Record")

    students = get_students()

    if students:

        student_ids = [
            student[0] for student in students
        ]

        student_id = st.selectbox(
            "Select Student ID to Delete",
            student_ids
        )

        selected_student = next(
            student for student in students
            if student[0] == student_id
        )

        st.warning(
            f"Student Name: {selected_student[1]}"
        )

        st.write(
            f"Course: {selected_student[3]}"
        )

        st.write(
            f"Email: {selected_student[4]}"
        )

        confirm = st.checkbox(
            "I confirm that I want to delete this record."
        )

        if st.button(
            "Delete Student",
            type="primary",
            use_container_width=True
        ):

            if confirm:

                delete_student(student_id)

                st.success(
                    "Student deleted successfully!"
                )

                st.rerun()

            else:

                st.error(
                    "Please confirm before deleting."
                )

    else:

        st.info("No students available to delete.")