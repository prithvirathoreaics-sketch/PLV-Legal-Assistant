import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

# 1. Load my secret key from the .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# 2. Simple App Setup
st.title("PLV Assistant - Nihal Vihar Station")
st.write("I built this to help me classify complaints during my shift.")

# 3. Text area for the visitor's problem
user_input = st.text_area("Enter the problem description:")

# 4. Button to run the AI
if st.button("Get BNS Sections"):
    if user_input:
        # Using the standard model
        model = genai.GenerativeModel('gemini-1.5-flash')

        # Simple prompt to the AI
        prompt = f"Help me classify this as a PLV: {user_input}. Give me the BNS sections and a Daily Register entry."

        # Get the answer
        response = model.generate_content(prompt)

        # Print it on the screen
        st.write("---")
        st.write("### Recommended Entry:")
        st.write(response.text)
    else:
        st.warning("You need to type something first!")