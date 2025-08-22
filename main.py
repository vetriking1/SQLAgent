import streamlit as st
from connecter import query_exec,get_available_table_names,get_table_info
from sql_agent import generate_query
import pandas as pd
import ollama

# Initialize the state

if "btn1" not in st.session_state:
    st.session_state.btn1 = False
if "btn2" not in st.session_state:
    st.session_state.btn2 = False
if "result" not in st.session_state:
    st.session_state.result = ""
if "query" not in st.session_state:
    st.session_state.query = ""
if "query_result" not in st.session_state:
    st.session_state.query_result = ""
if "show_info" not in st.session_state:
    st.session_state.show_info = 1
if "query_value" not in st.session_state:
    st.session_state.query_value = ""
if "edit" not in st.session_state:
    st.session_state.edit = 1

st.write("# SQL Agent")


col1,col2 = st.columns([3,1])

with col1:
    query_content = st.text_area("Enter the query task:")

with col2:
    table_name = st.selectbox(
        "Select the Table from the DB",
        get_available_table_names()
    )
    
info_btn = st.button("Show Table info")
if info_btn:
    st.session_state.show_info += 1

if st.session_state.show_info % 2 == 0:
    table_info = get_table_info(table_name)
    table_info = pd.DataFrame(
        {
            'Column Name': [col[0] for col in table_info],
            'Data Type': [col[1] for col in table_info],
            'Nullable': [col[2] for col in table_info],
            'Key': [col[3] for col in table_info],
            'Default Value': [col[4] for col in table_info],
            'Extra': [col[5] for col in table_info],
        }
    )
    st.write(table_info)

clicked = st.button("Create Query")

if clicked:
    st.session_state.result,st.session_state.query = generate_query(query_content,table_name)
    st.session_state.btn1 = True
    st.session_state.btn2 = False
if st.session_state.btn1:
    st.write("## The Generated MySQL Query:")
    st.write(st.session_state.result)
    st.session_state.query_value = st.session_state.query
    col1b,col2b = st.columns([1,1])
    with col1b:
        is_clicked = st.button("Execute the query")
    with col2b:
        want_edit = st.button("Edit Query")
    if is_clicked:
        st.session_state.query_result = query_exec(st.session_state.query)
        st.session_state.btn2 = True
    if want_edit:
        st.session_state.edit += 1
if st.session_state.edit % 2 == 0:
    edited_query = st.text_area("Edit The Query",value=st.session_state.query_value)
    st.session_state.result = "```sql\n" + edited_query + "\n ```"
    st.session_state.query = edited_query
if st.session_state.btn2:
    st.write(st.session_state.query_result)

