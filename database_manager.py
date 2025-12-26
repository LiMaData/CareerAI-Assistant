import os
import sqlite3
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

class DatabaseManager:
    def __init__(self):
        self.db_path = "data/knowledge.db"
        self.vector_db_path = "data/chroma_db"
        self.embeddings = OpenAIEmbeddings()
        self.vector_db = Chroma(
            persist_directory=self.vector_db_path, 
            embedding_function=self.embeddings
        )

    def add_to_sql(self, question, answer=None):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO qna (question, answer) VALUES (?, ?)", 
            (question, answer)
        )
        conn.commit()
        conn.close()

    def get_from_sql(self, question):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        # Simple fuzzy search or exact match
        cursor.execute(
            "SELECT answer FROM qna WHERE question LIKE ? AND answer IS NOT NULL", 
            (f"%{question}%",)
        )
        row = cursor.fetchone()
        conn.close()
        return row[0] if row else None

    def index_documents(self, text_files):
        documents = []
        for file_path in text_files:
            if os.path.exists(file_path):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    documents.append(Document(page_content=content, metadata={"source": file_path}))
        
        if documents:
            self.vector_db.add_documents(documents)
            print(f"Indexed {len(documents)} documents.")

    def search_rag(self, query):
        results = self.vector_db.similarity_search(query, k=3)
        return "\n".join([r.page_content for r in results])
