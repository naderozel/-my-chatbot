import streamlit as st
from groq import Groq

client = Groq(api_key=st.secrets["GROQ_API_KEY"])

st.title("🤖 My Chatbot")

audio_input = st.audio_input("record your audio")



prompt = st.chat_input("Type your message here....")

if "message_history" not in st.session_state:
    st.session_state.message_history = []

for message in st.session_state.message_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt:
    st.session_state.message_history.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Generating response..."):
            try:
                message_history = [{"role": "system", "content": "You are a helpful assistant."}]
                for msg in st.session_state.message_history:
                    message_history.append({"role": msg['role'], "content": msg['content']})
                response = client.chat.create(
                    model="openai/gpt-oss-120b",
                    messages=message_history,
                    max_tokens=500,
                    temperature=0.7
                )
                answer = response.choices[0].message.content

            except Exception as e:
                answer = e
        st.write(answer)
    st.session_state.message_history.append({"role": "assistant", "content": answer})
