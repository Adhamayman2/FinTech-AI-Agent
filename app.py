import ast
import streamlit as st

from core.database import get_db
from core.llm_factory import get_llm
from agent.agent_builder import get_agent
from ui.components import extract_last_sql_query, render_dataframe_and_chart

def clean_ai_response(raw_response):
    """دالة لتنظيف الرد القادم من الموديل من الأقواس البرمجية (الحنكشة)"""
    if isinstance(raw_response, str) and raw_response.strip().startswith("[{'type':"):
        try:
            parsed_list = ast.literal_eval(raw_response)
            return parsed_list[0].get('text', raw_response)
        except Exception:
            return raw_response
    elif isinstance(raw_response, list) and len(raw_response) > 0:
        return raw_response[0].get('text', str(raw_response))
    return raw_response

# ==========================================
# 1. إعدادات الصفحة الأساسية
# ==========================================
st.set_page_config(page_title="FinTech DWH AI Analyst", page_icon="🏦", layout="wide")

st.title("🏦 FinTech Data Warehouse — AI Analyst")
st.caption("Ask questions, get insights, tables, and auto-generated charts!")
st.divider()

# ==========================================
# 2. تهيئة الاتصال بقاعدة البيانات والموديل
# ==========================================
try:
    db = get_db()
    llm = get_llm()
    agent = get_agent(db, llm)
except Exception as e:
    st.error(f"❌ Initialization Error: {e}")
    st.stop()

# ==========================================
# 3. إدارة ذاكرة المحادثة (Session State)
# ==========================================
if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسائل السابقة عند عمل Refresh
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("query"):
            render_dataframe_and_chart(msg["query"], db._engine)

# ==========================================
# 4. معالجة سؤال المستخدم
# ==========================================
if user_input := st.chat_input("E.g., What is the total loan amount per branch?"):
    
    # حفظ وطباعة سؤال المستخدم
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # تشغيل الـ Agent وطباعة الرد
    with st.chat_message("assistant"):
        status = st.empty()
        status.status("🤔 Querying the Fabric Data Warehouse…", expanded=False)

        try:
            # تنفيذ الاستعلام عبر الذكاء الاصطناعي
            result = agent.invoke({"input": user_input})
            raw_answer = result.get("output", "No answer returned.")
            
            # ---> تنظيف الرد هنا قبل عرضه <---
            cleaned_answer = clean_ai_response(raw_answer)
            
            # استخراج كود الـ SQL لو موجود
            intermediate_steps = result.get("intermediate_steps", [])
            last_query = extract_last_sql_query(intermediate_steps) if intermediate_steps else None

            # مسح علامة التحميل وعرض الرد النظيف
            status.empty()
            st.markdown(cleaned_answer)
            
            # عرض الجدول والرسم البياني
            if last_query:
                render_dataframe_and_chart(last_query, db._engine)

            # حفظ النتيجة النظيفة في الذاكرة (عشان متضربش لما تعمل ريفريش)
            st.session_state.messages.append({
                "role": "assistant",
                "content": cleaned_answer, 
                "query": last_query
            })

        except Exception as e:
            status.empty()
            st.error(f"❌ Agent Error: {e}")