#Importing required libraries
from dotenv import load_dotenv 
import os
import pandas as pd
import streamlit as st 
from groq import Groq 

#Load all the environment variables 
load_dotenv()

client = Groq(api_key= os.getenv("GROQ_API_KEY"))

#Streamlit UI
st.set_page_config( page_title="AI Data Insight App",
    page_icon="📊",
    layout="centered")
st.title("📊 AI Data Insight App")

uploaded_file = st.file_uploader("Upload CSV file", type = "csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.write(df.head())
    prompt = f"Give a quick summary of the given data: \n {df.head().to_csv(index = False)}"
    response = client.chat.completions.create(
        model = "openai/gpt-oss-20b",
        messages= [
            {
                "role": "user", "content": prompt
            }
        ]
    )
    st.spinner("Analyzing data with AI...")
    st.subheader("🧠 AI Summary")
    st.write(response.choices[0].message.content)


