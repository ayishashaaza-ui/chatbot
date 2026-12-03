
import streamlit as st

st.set_page_config(
    page_title="Mini AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Mini AI Chatbot")
st.write("Hello! I am your chatbot. Ask me anything!")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.write(user_input)

    text = user_input.lower()

    if "hello" in text or "hi" in text:
        reply = "Hello! How can I help you today?"
    elif "how are you" in text:
        reply = "I am doing great! Thanks for asking."
    elif "your name" in text:
        reply = "I am Mini AI Chatbot."
    elif "python" in text:
        reply = "Python is a popular programming language."
    elif "bye" in text:
        reply = "Goodbye! Have a nice day!"
    else:
        reply = "Interesting question! I am still learning. Can you ask something else?"

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    with st.chat_message("assistant"):
        st.write(reply)
