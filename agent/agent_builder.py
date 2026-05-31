import streamlit as st
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langchain_community.agent_toolkits import create_sql_agent

from core.database import SQLDatabase
from core.config import AGENT_MAX_ITERATIONS
from agent.prompts import SYSTEM_PREFIX

@st.cache_resource(show_spinner="⚙️ Initializing Tool-Calling SQL Agent…")
def get_agent(_db: SQLDatabase, _llm):
    toolkit = SQLDatabaseToolkit(db=_db, llm=_llm)

    agent_executor = create_sql_agent(
        llm=_llm,
        toolkit=toolkit,
        # السر هنا: نص مباشر بيحل أزمة الاستدعاءات وبيشغل الـ Tool Calling بأمان
        agent_type="tool-calling", 
        prefix=SYSTEM_PREFIX,
        verbose=True,
        max_iterations=AGENT_MAX_ITERATIONS,
        # عشان نرجع خطوات التفكير للـ UI بدون مشاكل
        agent_executor_kwargs={
            "return_intermediate_steps": True,
            "handle_parsing_errors": True
        }
    )
    
    return agent_executor