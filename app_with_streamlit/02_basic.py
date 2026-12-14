import streamlit as st

st.title("This is something New!")

if st.button("Submit"):
    st.success("Request Sent to the backend!")


server = st.checkbox("On the server")

if server:
    st.write("Server is On")


serverName = st.radio("Which Server you are using : ",["AWS Cloud","Microsoft Azure","Google Cloud"])

st.slider("Model Temperature",1,500,10)

st.number_input("Enter your input value : ",min_value=0,max_value=250)


userName = st.text_input("Enter your name : ")
st.write(f"Hello {userName}, This is something crazy you ever found here!")
st.date_input("Enter DOB : ")




