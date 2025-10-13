import streamlit as st

st.title("Melhor música da Ariana Grande")
st.write("off the table!!!!")

música = st.text_input("Digite outra música: ")
if música:
  st.write(música.upper())
