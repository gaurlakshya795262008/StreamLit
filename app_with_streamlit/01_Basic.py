import streamlit as st

st.title("Streamlit Practice")
st.subheader("Working over AI applications")
st.text("The Streamlit is used for making the frontend faster for any ai application.")
items = st.write("Choose your favourite programming Language!")

st.selectbox("Pick you Favourite programming Language : ",["Python","Java","C","JavaScript","Nothing"])



st.write(f"You Chose {items}")

st.success("Request Sent Successfully!")
