import streamlit as st

st.title("This is something New!")

if st.button("Submit"):
    st.success("Request Sent to the backend!")


server = st.checkbox("On the server")

if server:
    st.write("Server is On")

