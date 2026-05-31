import pyodbc
from core.config import FABRIC_SERVER, FABRIC_DATABASE, FABRIC_USER, ODBC_DRIVER

print("⏳ Opening Microsoft Login Screen... Please check your Taskbar.")

odbc_str = (
    f"DRIVER={{{ODBC_DRIVER}}};"
    f"SERVER={FABRIC_SERVER};"
    f"DATABASE={FABRIC_DATABASE};"
    f"UID={FABRIC_USER};"
    f"Authentication=ActiveDirectoryInteractive;"
    f"Encrypt=yes;"
    f"TrustServerCertificate=no;"
    f"Connection Timeout=60;"
)

try:
    # السطر ده هيجبر شاشة مايكروسوفت تفتح غصب عنها لأننا بره Streamlit
    conn = pyodbc.connect(odbc_str)
    print("✅ Login Successful! Token is cached. You can now close this and run Streamlit.")
    conn.close()
except Exception as e:
    print(f"❌ Error: {e}")