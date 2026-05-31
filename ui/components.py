import pandas as pd
import streamlit as st

def extract_last_sql_query(intermediate_steps: list) -> str:
    """يستخرج آخر استعلام SQL قام الوكيل بتوليده"""
    for action, _ in reversed(intermediate_steps):
        tool = getattr(action, "tool", "")
        tool_input = getattr(action, "tool_input", "")
        if tool == "sql_db_query" and isinstance(tool_input, dict) and "query" in tool_input:
            return tool_input["query"]
        elif tool == "sql_db_query" and isinstance(tool_input, str):
            return tool_input
    return None

def render_dataframe_and_chart(query: str, engine):
    """ينفذ الاستعلام ويعرض الجدول، ويرسم رسم بياني تلقائي إن أمكن"""
    if not query:
        return
        
    try:
        st.markdown("**⚡ Generated SQL Query:**")
        st.code(query, language="sql")
        
        df = pd.read_sql(query, engine)
        if not df.empty:
            st.markdown("**📋 Data Results:**")
            st.dataframe(df.head(50), use_container_width=True)
            
            # Auto-Visualization Logic (Bar Chart)
            if len(df.columns) >= 2:
                col1_type = df.dtypes.iloc[0]
                col2_type = df.dtypes.iloc[1]
                
                # لو العمود التاني رقمي، نرسمه
                if pd.api.types.is_numeric_dtype(col2_type):
                    st.markdown("**📊 Auto-Generated Chart:**")
                    st.bar_chart(data=df, x=df.columns[0], y=df.columns[1])
                    
    except Exception as e:
        st.caption(f"Could not render Data or Chart. Internal error: {e}")