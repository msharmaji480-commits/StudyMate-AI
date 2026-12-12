
import streamlit as st

st.set_page_config(
    page_title="StudyMate AI",
    page_icon="📚",
    layout="wide"
)

st.title("📚 StudyMate AI")
st.subheader("Your Personal AI Learning Assistant")

st.write("Learn smarter. Revise faster. Achieve more.")

st.divider()

menu = st.sidebar.selectbox(
    "Choose a feature",
    [
        "Home",
        "Notes Maker",
        "Quiz Generator",
        "Doubt Solver",
        "Study Planner"
    ]
)

if menu == "Home":
    st.header("Welcome to StudyMate AI!")
    st.write("Your smart learning journey starts here.")

elif menu == "Notes Maker":
    st.header("📖 Notes Maker")
    topic = st.text_input("Enter your chapter name")
    if st.button("Generate Notes"):
        st.info("Our notes generator will be added next!")

elif menu == "Quiz Generator":
    st.header("🧠 Quiz Generator")
    st.write("Test your knowledge with AI-generated quizzes.")

elif menu == "Doubt Solver":
    st.header("🤖 Doubt Solver")
    question = st.text_area("Enter your question")
    if st.button("Solve Doubt"):
        st.info("AI doubt solving will be added next!")

elif menu == "Study Planner":
    st.header("📅 Study Planner")
    subject = st.text_input("Enter your subject")
    if st.button("Add Subject"):
        st.success(f"{subject} added!")
