import os
from dotenv import load_dotenv
from database_manager import DatabaseManager

load_dotenv(override=True)

# Ensure data directory exists
os.makedirs("data", exist_ok=True)

# Initialize SQL Table
db_path = "data/knowledge.db"
import sqlite3
conn = sqlite3.connect(db_path)
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS qna (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT NOT NULL,
    answer TEXT,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")
conn.commit()
conn.close()
print("SQL Database and table initialized.")

# Initialize RAG
try:
    db = DatabaseManager()
    print("DatabaseManager initialized.")
    db.index_documents(["me/linkedin_lima.txt", "me/summary.txt"])
    print("Documents indexed.")
except Exception as e:
    print(f"Error initializing RAG: {e}")
