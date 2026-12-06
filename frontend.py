
import streamlit as st
import requests

# FastAPI Backend URL
API_URL = "http://127.0.0.1:8000/api"

# Page Configuration
st.set_page_config(
    page_title="Student Management System",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Management System")
st.write("Manage Students using FastAPI and MySQL")

st.divider()


# =====================================
# 1. GET ALL STUDENTS
# =====================================

def get_students():

    try:
        response = requests.get(
            f"{API_URL}/students",
            timeout=10
        )

        response.raise_for_status()

        result = response.json()

        if result.get("status"):
            return result.get("data", [])

        st.warning(result.get("message", "Unable to fetch students"))
        return []

    except requests.RequestException as e:
        st.error(f"Error fetching students: {e}")
        return []


# =====================================
# 2. GET STUDENT BY ID
# =====================================

def get_student_by_id(student_id):

    try:
        response = requests.get(
            f"{API_URL}/students/{student_id}",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as e:
        st.error(f"Error fetching student: {e}")
        return None


# =====================================
# 3. ADD STUDENT
# =====================================

def add_student(name, course, fee):

    try:

        student = {
            "name": name,
            "course": course,
            "fee": fee
        }

        response = requests.post(
            f"{API_URL}/students",
            json=student,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as e:
        st.error(f"Error adding student: {e}")
        return None


# =====================================
# 4. UPDATE STUDENT
# =====================================

def update_student(student_id, name, course, fee):

    try:

        student = {
            "name": name,
            "course": course,
            "fee": fee
        }

        response = requests.put(
            f"{API_URL}/students/{student_id}/update",
            json=student,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as e:
        st.error(f"Error updating student: {e}")
        return None


# =====================================
# 5. DELETE STUDENT
# =====================================

def delete_student(student_id):

    try:

        response = requests.delete(
            f"{API_URL}/students/{student_id}/delete",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException as e:
        st.error(f"Error deleting student: {e}")
        return None


# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Operation",
    [
        "View Students",
        "Add Student",
        "Update Student",
        "Delete Student"
    ]
)


# =====================================
# 1. VIEW STUDENTS
# =====================================

if menu == "View Students":

    st.subheader("📋 All Students")

    if st.button("Refresh Students"):
        st.rerun()

    students = get_students()

    if students:

        st.success(f"Total Students: {len(students)}")

        st.dataframe(
            students,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No students found.")


# =====================================
# 2. ADD STUDENT
# =====================================

elif menu == "Add Student":

    st.subheader("➕ Add New Student")

    with st.form("add_student_form"):

        name = st.text_input("Student Name")

        course = st.text_input("Course")

        fee = st.number_input(
            "Course Fee",
            min_value=1,
            step=100
        )

        submit = st.form_submit_button("Add Student")

        if submit:

            if not name.strip() or not course.strip():

                st.warning("Please enter student name and course.")

            else:

                result = add_student(name, course, fee)

                if result and result.get("status"):

                    st.success("Student added successfully!")

                    st.json(result)

                elif result:

                    st.error(result.get("message", "Unable to add student"))


# =====================================
# 3. UPDATE STUDENT
# =====================================

elif menu == "Update Student":

    st.subheader("✏️ Update Student")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    if st.button("Fetch Student"):

        result = get_student_by_id(student_id)

        if result and result.get("status"):

            st.session_state["student_data"] = result["data"]
            st.session_state["student_id"] = student_id

        elif result:

            st.error(result.get("message", "Student not found"))

            st.session_state.pop("student_data", None)

    if "student_data" in st.session_state:

        student = st.session_state["student_data"]

        st.success("Student found! Update the details below.")

        with st.form("update_student_form"):

            name = st.text_input(
                "Student Name",
                value=student["name"]
            )

            course = st.text_input(
                "Course",
                value=student["course"]
            )

            fee = st.number_input(
                "Course Fee",
                min_value=1,
                value=int(student["fee"]),
                step=100
            )

            update = st.form_submit_button("Update Student")

            if update:

                if not name.strip() or not course.strip():

                    st.warning("Name and course cannot be empty.")

                else:

                    result = update_student(
                        st.session_state["student_id"],
                        name,
                        course,
                        fee
                    )

                    if result and result.get("status"):

                        st.success("Student updated successfully!")

                        st.session_state.pop("student_data", None)

                    elif result:

                        st.error(result.get("message", "Update failed"))


# =====================================
# 4. DELETE STUDENT
# =====================================

elif menu == "Delete Student":

    st.subheader("🗑️ Delete Student")

    student_id = st.number_input(
        "Enter Student ID",
        min_value=1,
        step=1
    )

    confirm = st.checkbox("I confirm that I want to delete this student.")

    if st.button("Delete Student", type="primary"):

        if not confirm:

            st.warning("Please confirm before deleting.")

        else:

            result = delete_student(student_id)

            if result and result.get("status"):

                st.success("Student deleted successfully!")

            elif result:

                st.error(result.get("message", "Unable to delete student"))
