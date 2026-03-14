import streamlit as st
from database import add_user, check_user


def signup():

    st.subheader("Create Account")

    username = st.text_input("Username", key="signup_user")
    password = st.text_input("Password", type="password", key="signup_pass")

    if st.button("Signup"):

        if username == "" or password == "":
            st.warning("Please enter username and password")

        else:
            add_user(username, password)
            st.success("Account created successfully")
            st.info("Now go to Login tab")


def login():

    st.subheader("Login")

    username = st.text_input("Username", key="login_user")
    password = st.text_input("Password", type="password", key="login_pass")

    if st.button("Login"):

        user = check_user(username, password)

        if user:

            st.session_state.logged_in = True
            st.session_state.username = username

            st.success("Login successful")
            st.rerun()

        else:

            st.error("Invalid credentials")