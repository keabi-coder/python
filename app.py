import streamlit as st

# Title
st.title("Simple Streamlit Demo 🚀")

# Text
st.write("This is your first python private repo app!")

# Input
name = st.text_input("Enter your name:")

# Button
if st.button("Say Hello"):
    if name:
        st.success(f"Hello, {name}!")
    else:
        st.warning("Please enter your name first.")

# Slider
age = st.slider("Select your age", 0, 100, 18)
st.write("Your age is:", age)

# Checkbox
if st.checkbox("Show secret message"):
    st.info("Streamlit is super easy and powerful 😄")
