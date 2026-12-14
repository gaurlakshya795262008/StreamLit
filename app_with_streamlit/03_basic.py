import streamlit as st


col1, col2 = st.columns(2)

with col1:
    st.header("Name")
    if st.button("Add Imagea"):
            st.image("https://unsplash.com/photos/man-taking-a-photo-on-a-mountain-at-sunset-9tKET3iOYAM",width=100)

with col2:
    st.header("Skill")
    if st.button("Add Image"):
        st.image("https://images.unsplash.com/photo-1791796478916-efd6e46cee24?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",width=100)


name = st.sidebar.text_input("Enter your name : ")
tea = st.sidebar.selectbox("Which Server you are using : ",["AWS Cloud","Microsoft Azure","Google Cloud"])

st.sidebar.image("https://images.unsplash.com/photo-1791796478916-efd6e46cee24?w=600&auto=format&fit=crop&q=60&ixlib=rb-4.1.0&ixid=NHwxMjA3fDA%3D",width=300)

with st.expander("Instruction to be followed : "):
    st.write("""
    1. Do not sleep at night
    2. Do not drink 1L of water
    3. Code Overnight alone with Music
    """)

st.markdown("### Agentic AI ")
st.markdown("> This is the AI series!")
st.markdown("""
```bash
print("Hello World!")

""")


