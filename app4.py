import streamlit as st
st.title(" chatbot")

Question=st.text_input("Ask me anything")


if st.button("send"):
    st.write("you asked",Question)
    st.write("chatbot is on the process i will reply soon ")