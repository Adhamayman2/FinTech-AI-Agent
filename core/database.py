import struct
import pyodbc
import streamlit as st
from sqlalchemy import create_engine
# التعديل الأول: استدعاء المكتبتين مع بعض
from azure.identity import DefaultAzureCredential, InteractiveBrowserCredential
from langchain_community.utilities import SQLDatabase
from core.config import (
    FABRIC_SERVER, FABRIC_DATABASE, ODBC_DRIVER, ALLOWED_TABLES
)

@st.cache_resource(show_spinner="🔌 Authenticating with Azure/Fabric…")
def get_db() -> SQLDatabase:
    # التعديل التاني: الذكاء في اختيار طريقة تسجيل الدخول
    try:
        # 1. على السيرفر (Azure): هيقرا الهوية المدارة أوتوماتيك من تحت الترابيزة
        credential = DefaultAzureCredential()
        token = credential.get_token("https://database.windows.net/.default").token
    except Exception:
        # 2. على جهازك (Local): لو فشل، هيفتح المتصفح المعتاد لتسجيل الدخول
        credential = InteractiveBrowserCredential()
        token = credential.get_token("https://database.windows.net/.default").token
    
    # 3. تشفير الـ Token عشان يتبعت للداتابيز مباشرة
    token_bytes = token.encode("UTF-16-LE")
    token_struct = struct.pack(f'<I{len(token_bytes)}s', len(token_bytes), token_bytes)
    
    # 4. بيانات الاتصال (من غير أي يوزر أو باسورد)
    odbc_str = (
        f"DRIVER={{{ODBC_DRIVER}}};"
        f"SERVER={FABRIC_SERVER};"
        f"DATABASE={FABRIC_DATABASE};"
        f"Encrypt=yes;"
        f"TrustServerCertificate=no;"
        f"Connection Timeout=60;"
    )
    
    # 5. حقن الـ Token جوه الاتصال
    def get_conn():
        SQL_COPT_SS_ACCESS_TOKEN = 1256
        return pyodbc.connect(odbc_str, attrs_before={SQL_COPT_SS_ACCESS_TOKEN: token_struct})
    
    # 6. إنشاء محرك قاعدة البيانات
    engine = create_engine(
        "mssql+pyodbc://", 
        creator=get_conn,
        pool_pre_ping=True,
        pool_recycle=1800,
        echo=False,
    )

    return SQLDatabase(
        engine,
        schema="dw",  # <--- الكلمة السحرية دي هي اللي هتحل المشكلة
        include_tables=ALLOWED_TABLES,
        sample_rows_in_table_info=0, 
        view_support=False,
    )