import os
from dotenv import load_dotenv

load_dotenv()

LLM_PROVIDER = os.getenv("LLM_PROVIDER", "gemini").lower()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

FABRIC_SERVER = os.getenv("FABRIC_SERVER")
FABRIC_DATABASE = os.getenv("FABRIC_DATABASE")
FABRIC_USER = os.getenv("FABRIC_USER")
FABRIC_PASSWORD = os.getenv("FABRIC_PASSWORD")
ODBC_DRIVER = os.getenv("ODBC_DRIVER", "ODBC Driver 18 for SQL Server")

AGENT_MAX_ITERATIONS = 8

# حدد الجداول اللي عايز الـ AI يشتغل عليها
# حدد الجداول اللي عايز الـ AI يشتغل عليها (مطابقة للي في Fabric)
ALLOWED_TABLES = [
    "Fact_Transaction", 
    "Fact_Loan_Repayment", 
    "Fact_Login_Attempt",
    "Dim_Customer", 
    "Dim_Account", 
    "Dim_Date",
    "Dim_Bank",
    "Dim_Loan_Contract",
    "Dim_Location",
    "Dim_Merchant",
    "Dim_ML_Model",
    "Dim_Time",
    "Dim_Txn_Rule"
]