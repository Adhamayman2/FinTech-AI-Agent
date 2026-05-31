import streamlit as st
from core.config import GEMINI_API_KEY
from langchain_google_genai import ChatGoogleGenerativeAI

@st.cache_resource(show_spinner="🧠 Loading Gemini 3.5 Flash…")
def get_llm():
    return ChatGoogleGenerativeAI(
        google_api_key=GEMINI_API_KEY,
        model="gemini-3.5-flash",  # الاسم اللي إنت جايبه من الداشبورد بنفسك
        ##model="gemini-3.1-flash-lite",
        temperature=0, 
    )