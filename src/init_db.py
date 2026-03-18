import sqlite3
import os
from pathlib import Path

# Create db directory if it doesn't exist
Path("db").mkdir(exist_ok=True)

# Connect to SQLite database
conn = sqlite3.connect("db/monitor.db")
cursor = conn.cursor()

# Create questions table
cursor.execute("""
CREATE TABLE IF NOT EXISTS questions (
    question_id TEXT PRIMARY KEY,
    source TEXT NOT NULL,  -- reddit, twitter, stackoverflow
    url TEXT NOT NULL,
    content TEXT NOT NULL,
    draft_content TEXT,
    status TEXT DEFAULT 'draft',  -- draft, approved
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
""")

# Create indexes for better performance
cursor.execute("CREATE INDEX IF NOT EXISTS idx_status ON questions(status)")
cursor.execute("CREATE INDEX IF NOT EXISTS idx_source ON questions(source)")

conn.commit()
conn.close()

print("Database initialized successfully!")