#With All 3 Extensions
import streamlit as st
import pandas as pd
import os

st.title("Contact Info Collector")

# --- Extension 1: Session State Counter ---
if "register_count" not in st.session_state:
    st.session_state.register_count = 0

st.write(f"Total registrations this session: **{st.session_state.register_count}**")

# --- Core Form ---
with st.form(key="my_form"):
    first_name = st.text_input("First Name")
    last_name = st.text_input("Last Name")
    favourite_number = st.number_input("Favourite Number", step=1)
    submitted = st.form_submit_button("Register")

if submitted:
    if first_name == "" or last_name == "":
        st.error("First Name and Last Name cannot be empty.")
    else:
        new_data = pd.DataFrame([[first_name, last_name, int(favourite_number)]],
                                columns=["First Name", "Last Name", "Favourite Number"])
        file_exists = os.path.isfile("contacts.csv")
        new_data.to_csv("contacts.csv", mode="a", header=not file_exists, index=False)
        st.session_state.register_count += 1
        st.success(f"Contact registered! Total this session: {st.session_state.register_count}")

# --- Extension 2: File Uploader ---
st.subheader("Upload Your Own CSV")
uploaded_file = st.file_uploader("Upload a contacts CSV", type=["csv"])
if uploaded_file:
    df_uploaded = pd.read_csv(uploaded_file)
    st.dataframe(df_uploaded, use_container_width=True)

# --- Display contacts.csv ---
st.subheader("Registered Contacts")
if os.path.isfile("contacts.csv"):
    df = pd.read_csv("contacts.csv")
    st.dataframe(df, use_container_width=True)
else:
    st.info("No contacts registered yet.")

# --- Extension 3: AI Chatbot ---
st.subheader("Ask AI Assistant")
user_input = st.chat_input("Ask something...")
if user_input:
    st.chat_message("user").write(user_input)
    st.chat_message("assistant").write(
        "AI integration requires an OpenAI/Anthropic API key. Connect your key to enable this feature."
    )
