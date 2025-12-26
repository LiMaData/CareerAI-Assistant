import os
import requests
import json
from database_manager import DatabaseManager

db_manager = DatabaseManager()

def push_notification(message):
    """Sends a push notification to Li Ma's phone via Pushover."""
    pushover_user = os.getenv("PUSHOVER_USER")
    pushover_token = os.getenv("PUSHOVER_TOKEN")
    url = "https://api.pushover.net/1/messages.json"
    payload = {"user": pushover_user, "token": pushover_token, "message": message}
    try:
        requests.post(url, data=payload)
        return "Notification sent successfully."
    except Exception as e:
        return f"Failed to send notification: {e}"

def record_unknown_question(question):
    """Records a question to the SQL database and notifies Li Ma to answer it."""
    db_manager.add_to_sql(question)
    push_notification(f"New question for CareerAI: {question}")
    return "I've recorded your question and notified my creator. I will have an answer for you soon!"

# Tool Metadata for OpenAI
tools_schema = [
    {
        "type": "function",
        "function": {
            "name": "record_unknown_question",
            "description": "Call this when the AI cannot answer a specific question about Li Ma's career or personal details.",
            "parameters": {
                "type": "object",
                "properties": {
                    "question": {"type": "string", "description": "The unanswered question."}
                },
                "required": ["question"]
            }
        }
    }
]
