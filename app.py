import streamlit as st
import random

st.set_page_config(page_title="Random Student Order", layout="centered")

st.title("🎲 Random Student Order Generator")
st.write("Upload a `.txt` file with one student name per line.")

uploaded_file = st.file_uploader("Upload student list (.txt)", type="txt")

# Initialize session state
if "students" not in st.session_state:
    st.session_state.students = []

if uploaded_file and not st.session_state.students:
    students = uploaded_file.read().decode("utf-8").splitlines()
    st.session_state.students = [s.strip() for s in students if s.strip()]
    random.shuffle(st.session_state.students)

if st.session_state.students:

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Reshuffle"):
            random.shuffle(st.session_state.students)

    with col2:
        export_text = "\n".join(
            f"{i+1}. {name}" for i, name in enumerate(st.session_state.students)
        )
        st.download_button(
            label="⬇️ Export as TXT",
            data=export_text,
            file_name="random_student_order.txt",
            mime="text/plain"
        )

    # Display paste-ready output
    output = "\n".join(
        f"{i+1}. {name}" for i, name in enumerate(st.session_state.students)
    )

    st.subheader("📋 Randomized List (Paste-Ready)")
    st.text_area(
        label="",
        value=output,
        height=300
    )
