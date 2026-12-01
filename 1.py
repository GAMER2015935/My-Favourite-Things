import streamlit as st

st.title("My Favourite Things")

colour = st.radio(
    "Choose your favourite colour:",
    ["Green", "Blue", "Red", "Black", "Yellow"]
)

fruit = st.selectbox(
    "Choose your favourite fruit:",
    ["Apple", "Mango", "Banana", "Orange", "Grapes"]
)

coding = st.checkbox("I like coding")

if st.button("Show My Favourite Things"):
    st.success("Your Favourite Things!")
    st.write("Favourite Colour:", colour)
    st.write("Favourite Fruit:", fruit)
    st.write("Do you like coding?", "Yes" if coding else "No")
                   
