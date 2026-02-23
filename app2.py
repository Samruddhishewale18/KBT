import streamlit as st
st.title(" welcome to app")
age=st.slider("select your age",1,100)
city=st.selectbox("select your city",["delhi","NAshik"])
if st.button("show details"):
    st.write("Age",age)
    st.write("city",city)