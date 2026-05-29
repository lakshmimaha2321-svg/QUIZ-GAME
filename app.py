import streamlit as st
import time

st.title("🎮 Quiz Game App")

questions = [
    {"q": "What is the capital of India?", "options": ["Mumbai", "Delhi", "Chennai", "Kolkata"], "answer": "Delhi"},
    {"q": "What is 5 + 3?", "options": ["5", "8", "10", "15"], "answer": "8"},
    {"q": "Which language is used for AI?", "options": ["Python", "HTML", "CSS", "PHP"], "answer": "Python"},
    {"q": "Which is the largest planet?", "options": ["Earth", "Mars", "Jupiter", "Venus"], "answer": "Jupiter"},
    {"q": "Boiling point of water?", "options": ["50°C", "100°C", "150°C", "200°C"], "answer": "100°C"},
    {"q": "National animal of India?", "options": ["Lion", "Tiger", "Elephant", "Leopard"], "answer": "Tiger"},
    {"q": "How many days in a year?", "options": ["365", "360", "366", "364"], "answer": "365"},
    {"q": "Fastest land animal?", "options": ["Cheetah", "Lion", "Tiger", "Horse"], "answer": "Cheetah"},
    {"q": "What is H2O?", "options": ["Salt", "Oxygen", "Water", "Hydrogen"], "answer": "Water"},
    {"q": "Which star is the Sun?", "options": ["Red Giant", "White Dwarf", "Main Sequence", "Neutron"], "answer": "Main Sequence"}
]

name = st.text_input("Enter your name:")

if "score" not in st.session_state:
    st.session_state.score = 0
if "q_index" not in st.session_state:
    st.session_state.q_index = 0
if "start_time" not in st.session_state:
    st.session_state.start_time = time.time()

if st.button("🔁 Restart Game"):
    st.session_state.score = 0
    st.session_state.q_index = 0
    st.session_state.start_time = time.time()
    st.rerun()

if name:
    q_index = st.session_state.q_index

    if q_index < len(questions):
        q = questions[q_index]

        st.subheader(q["q"])

        remaining_time = 30 - int(time.time() - st.session_state.start_time)
        st.write(f"⏱️ Time Left: {remaining_time} sec")

        if remaining_time <= 0:
            st.warning("⛔ Time Over!")
            st.session_state.q_index += 1
            st.session_state.start_time = time.time()
            st.rerun()

        answer = st.radio("Choose answer:", q["options"], key=q_index)

        if st.button("Submit Answer"):
            if answer == q["answer"]:
                st.success("✔ Correct!")
                st.session_state.score += 1
            else:
                st.error("❌ Wrong!")

            st.session_state.q_index += 1
            st.session_state.start_time = time.time()
            st.rerun()

    else:
        st.subheader(f"🎯 Final Score: {st.session_state.score}/10")

        score = st.session_state.score

        if score == 10:
            st.write("🔥 Excellent performance!")
            st.write("You have mastered everything.")
            st.write("Keep practicing advanced quizzes.")
            st.write("You are a Quiz Champion 🏆")
            st.write("Keep up the consistency!")

        elif score >= 7:
            st.write("👍 Good job!")
            st.write("Strong knowledge level.")
            st.write("Improve small weak areas.")
            st.write("Practice more to become perfect.")
            st.write("Almost expert level 🚀")

        elif score >= 4:
            st.write("🙂 Not bad!")
            st.write("Basic knowledge is fine.")
            st.write("Need more practice.")
            st.write("Try again to improve.")
            st.write("You can do better 💪")

        else:
            st.write("📚 Needs improvement!")
            st.write("Start from basics.")
            st.write("Practice daily.")
            st.write("Don't give up.")
            st.write("Keep trying 🌟")