import streamlit as st
import requests
BASE_URL = "http://127.0.0.1:8000"

if "login" not in st.session_state:
    st.session_state.login = False
if not st.session_state.login:
    st.title("Login")
    email = st.text_input("📧 Email")
    password = st.text_input("🔑 Password", type="password")
    if st.button("➡️ Login"):
        res = requests.post(
            f"{BASE_URL}/login",json={"email": email, "password": password})
        data = res.json()
        if "message" in data:
            st.session_state.login = True
            st.success("✅Login successful")
            st.rerun()
        else:
            st.error("❌Invalid Email or Password")
else:
    st.title("🤖 AI Learning Platform")
    with st.sidebar:
        st.subheader("⚙️Learning Settings")
        topic = st.text_input("📘 Enter Topic")
        language = st.selectbox("🌐Language",["English", "Tamil", "Hindi", "Malayalam", "Arabic"])
        difficulty = st.selectbox("🎯Difficulty",["Easy", "Medium", "Hard"])
        st.markdown("---")
        if st.button("🚪Logout"):
            st.session_state.login = False
            st.rerun()
    tab1, tab2, tab3 = st.tabs([
        "📖Learning Material",
        "📝Practice Questions",
        "📊Evaluation"])
    with tab1:
        if st.button("🚀 Generate Learning Material"):
            res=requests.post(f"{BASE_URL}/learning",
            json={
                    "topic": topic,
                    "language": language,
                    "difficulty": difficulty})
            st.markdown(res.json().get("content", "No content returned"))
    with tab2:
        if st.button("📝 Generate Questions"):
            res=requests.post(f"{BASE_URL}/questions",json={
                    "topic": topic,
                    "language": language,
                    "difficulty": difficulty})
            st.markdown(res.json().get("questions", "No questions returned"))
    with tab3:
        st.subheader("📂Upload File")
        uploaded_file = st.file_uploader("Upload your  file",type=["txt"])
        if st.button("📊 Evaluate"):
            if uploaded_file is None:
                st.warning("⚠️Please upload a text file")
            else:
                res=requests.post(
                    f"{BASE_URL}/evaluate",
                    data={"language": language},
                    files={"file": uploaded_file})
                st.success(res.json().get("result", "No result returned"))
