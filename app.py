import streamlit as st
from agents.sales_agent import SalesAgent

st.set_page_config(page_title="EY Retail Agent", layout="wide")

agent = SalesAgent()

st.title("🛍️ EY Omnichannel Retail AI Assistant")

channel = st.radio("Choose Channel", ["Mobile App", "In-Store Kiosk"])

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("How can I help you today?")

if user_input:
    st.session_state.chat_history.append(("user", user_input))
    response = agent.handle(user_input, channel)
    st.session_state.chat_history.append(("assistant", response))

for sender, msg in st.session_state.chat_history:
    if sender == "user":
        st.chat_message("user").write(msg)
    else:
        st.chat_message("assistant").write(msg)
