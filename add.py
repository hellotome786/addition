import streamlit as st

st.title("Simple Addition App")

num1 = st.number_input("Enter first number")
num2 = st.number_input("Enter second number")

answer = num1 + num2

st.write("Answer:", answer)