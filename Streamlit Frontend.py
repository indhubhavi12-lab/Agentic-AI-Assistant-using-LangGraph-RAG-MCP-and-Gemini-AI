import streamlit as st
import requests

st.title("Agentic AI Assistant")

task = st.text_input(
    "Enter Your Task"
)

if st.button("Run"):

    response = requests.post(
        "http://127.0.0.1:8000/task",
        params={"task": task}
    )

    data = response.json()

    st.write(data["final_output"])