import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/query"

st.title("Document Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear Chat"):
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                res = requests.post(API_URL, json={"text": prompt}, timeout=10)
                res.raise_for_status()
                data = res.json()

                if "answer" in data:
                    answer = data["answer"]
                else:
                    answer = f"Error: {data.get('error', 'Unknown error')}"

            except Exception as e:
                answer = "⚠️ Server error. Try again."
                st.error(f"API error: {e}")

            st.markdown(answer)
            st.session_state.messages.append({"role": "assistant", "content": answer})