import streamlit as st

num1 = st.number_input("Number 1", value=0)
num2 = st.number_input("Number 2", value=0)

if st.button("Add Numbers"):
    result = num1 + num2
    st.write(f"The sum is: {result}")