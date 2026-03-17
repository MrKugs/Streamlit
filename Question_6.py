import streamlit as st

st.title("My Mini App")

# Inputs
name = st.text_input("Enter your name:")
num1 = st.number_input("Number 1", value=0)
num2 = st.number_input("Number 2", value=0)
show_greeting = st.checkbox("Show Greeting")

# Submit button logic
if st.button("Submit"):
    if name:
        st.write(f"Hello, {name}!")
    
    result = num1 + num2
    st.write(f"The sum of your numbers is {result}.")
    
    if show_greeting:
        st.write("Have a nice day!")