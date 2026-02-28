import streamlit as st
from sql_engine import explain_sql

st.set_page_config(page_title="AI SQL Explainer", layout="centered")

st.title("🧠 AI SQL Explainer (Local LLM)")
st.caption("Powered by Ollama + Gemma 2B")

option = st.radio(
    "Choose input method:",
    ("Write SQL Query", "Upload SQL File")
)

sql_input = ""

if option == "Write SQL Query":
    sql_input = st.text_area("Enter your SQL query:", height=200)

elif option == "Upload SQL File":
    uploaded_file = st.file_uploader("Upload .sql file", type=["sql"])
    if uploaded_file is not None:
        sql_input = uploaded_file.read().decode("utf-8")
        st.text_area("Preview:", sql_input, height=200)

if st.button("Explain Query"):

    if not sql_input.strip():
        st.warning("Please provide a SQL query.")
    else:
        with st.spinner("Analyzing query..."):
            result = explain_sql(sql_input)

        st.subheader("📊 AI Analysis")
        st.markdown(result)