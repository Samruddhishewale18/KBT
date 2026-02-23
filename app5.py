import streamlit as st


st.markdown("""
<style>
           
    .main {
        background-color: #e3f2fd;
    }

    .stForm {
        background-color: beige;
        padding: 25px;
        border-radius: 10px;
        box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
    }

    h1 {
        text-align: center;
        color: #2c3e50;
    }

    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 8px;
        height: 3em;
        width: 100%;
    }
    

</style>











""", unsafe_allow_html=True) 
st.title("Student Form")

with st.form("student_form"):
    name = st.text_input("Enter your name")
    age = st.number_input("Enter your age", step=1)
    student_class = st.text_input("Enter your class")

    submit = st.form_submit_button("Submit")

if submit:
    st.success("Form Submitted Successfully!")
    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Class:", student_class)