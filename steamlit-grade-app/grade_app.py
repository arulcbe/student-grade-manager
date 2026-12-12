import pandas as pd
import streamlit as st

# ---------------------------------------------------------
# Page Configuration & Custom Styling
# ---------------------------------------------------------
st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide",
)

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    div[data-testid="stMetric"] {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        padding: 1rem 1.25rem;
        border-radius: 0.75rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------
# Core Logic
# ---------------------------------------------------------
def get_grade(mark: float) -> str:
    """Return letter grade A-E for a valid mark between 0 and 100."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def style_grade(val: str) -> str:
    """Apply subtle color-coding to letter grades in the dataframe."""
    colors = {
        "A": "background-color: #d1fae5; color: #065f46; font-weight: 700;",
        "B": "background-color: #dbeafe; color: #1e40af; font-weight: 700;",
        "C": "background-color: #fef3c7; color: #92400e; font-weight: 700;",
        "D": "background-color: #ffedd5; color: #9a3412; font-weight: 700;",
        "E": "background-color: #fee2e2; color: #991b1b; font-weight: 700;",
    }
    return colors.get(val, "")


# ---------------------------------------------------------
# Session State Initialization
# ---------------------------------------------------------
if "students" not in st.session_state:
    st.session_state.students = []

# ---------------------------------------------------------
# Header
# ---------------------------------------------------------
st.title("🎓 Student Grade Manager")
st.caption("Add student scores, automatically compute grades, and track class performance.")
st.divider()

# ---------------------------------------------------------
# Main Layout: Left Form | Right Dashboard
# ---------------------------------------------------------
left_col, right_col = st.columns([1, 2], gap="large")

with left_col:
    st.subheader("Add Student")
    with st.form("add_student_form", clear_on_submit=True):
        name = st.text_input("Student Name", placeholder="e.g., Priya Sharma")
        mark_input = st.number_input(
            "Mark (0 – 100)",
            min_value=0.0,
            max_value=100.0,
            value=85.0,
            step=1.0,
            format="%g",
        )
        submitted = st.form_submit_button("Add Student", use_container_width=True, type="primary")

        if submitted:
            clean_name = name.strip()
            if not clean_name:
                st.error("Student name cannot be empty.")
            elif not (0 <= mark_input <= 100):
                st.error("Invalid mark: must be between 0 and 100.")
            else:
                # Store as int if whole number (e.g., 92.0 -> 92) for clean display
                formatted_mark = int(mark_input) if float(mark_input).is_integer() else round(float(mark_input), 2)
                grade = get_grade(formatted_mark)

                st.session_state.students.append(
                    {
                        "Name": clean_name,
                        "Mark": formatted_mark,
                        "Grade": grade,
                    }
                )
                st.success(f"Added **{clean_name}** (Mark: {formatted_mark}, Grade: {grade})")

    # Grading scale reference expander
    with st.expander("View Grading Scale"):
        st.markdown(
            """
            - **A:** 90 – 100
            - **B:** 80 – 89
            - **C:** 70 – 79
            - **D:** 60 – 69
            - **E:** Below 60
            """
        )

with right_col:
    st.subheader("Class Results")

    if not st.session_state.students:
        st.info("No students added yet. Use the form on the left to add your first student.")
    else:
        marks = [s["Mark"] for s in st.session_state.students]
        average = sum(marks) / len(marks)
        highest = max(marks)
        lowest = min(marks)

        # Class Metrics Row
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Total Students", len(st.session_state.students))
        m2.metric("Class Average", f"{average:.1f}")
        m3.metric("Highest Mark", f"{highest}")
        m4.metric("Lowest Mark", f"{lowest}")

        st.write("")  # Visual spacing

        # Results Table
        df = pd.DataFrame(st.session_state.students)
        styled_df = df.style.map(style_grade, subset=["Grade"])

        st.dataframe(
            styled_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Name": st.column_config.TextColumn("Student Name", width="medium"),
                "Mark": st.column_config.NumberColumn("Mark", format="%g", width="small"),
                "Grade": st.column_config.TextColumn("Grade", width="small"),
            },
        )

        # Option to reset records
        if st.button("Clear All Records", type="secondary"):
            st.session_state.students = []
            st.rerun()