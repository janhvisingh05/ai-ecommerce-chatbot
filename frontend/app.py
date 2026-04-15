import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="AI Shopping Assistant")

st.title("🛒 Smart AI Shopping Assistant")

# login
if "user" not in st.session_state:
    email = st.text_input("Enter your email")

    if st.button("Login"):
        res = requests.post(f"{API_URL}/login", json={"email": email})
        st.session_state["user"] = res.json()
        st.session_state["messages"] = []
        st.rerun()

# chat
if "user" in st.session_state:

    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input("Ask anything (cheap phone, buy iphone, track order...)")

    if prompt:
        st.session_state["messages"].append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        res = requests.post(
            f"{API_URL}/chat",
            json={
                "query": prompt,
                "user_id": st.session_state["user"]["user_id"]
            }
        )

        if res.status_code == 200:
            reply = res.json()["response"]
        else:
            reply = "⚠️ Backend error"

        st.session_state["messages"].append({"role": "assistant", "content": reply})

        with st.chat_message("assistant"):
            st.markdown(reply)