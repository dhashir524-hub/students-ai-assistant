
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Student AI Assistant",
    page_icon="🎓",
    layout="centered"
)

# Application heading
st.title("🎓 Student AI Assistant")

st.write(
    "Welcome! I am your AI study companion. "
    "Ask me anything about your studies."
)

# Chat input
user_question = st.chat_input("Type your question here...")

# Display user question
if user_question:
    st.chat_message("user").write(user_question)

    st.chat_message("assistant").write(
        "Hello! Your Student AI Assistant is under development. "
        "Soon, I will answer your academic questions using AI!"
    )
