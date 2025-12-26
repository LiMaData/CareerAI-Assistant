import gradio as gr
from brain import ai  # Import the modular agentic brain

class CareerConversationApp:
    def __init__(self):
        self.ai = ai  # Use the specialized CareerAI instance
        self.name = "Li Ma"

    def chat(self, message, history):
        """
        The main chat function for the Gradio interface.
        It delegates all reasoning, research, and tool-calling to the Brain module.
        """
        # Under the hood, this now uses:
        # 1. RAG (ChromaDB)
        # 2. SQL Persistence for Q&A loop
        # 3. Agentic Evaluation
        # 4. Commercial Tools (Pushover Notifications)
        return self.ai.chat(message, history)

# Create the application instance
app_instance = CareerConversationApp()

# Define the Gradio Interface
def launch():
    demo = gr.ChatInterface(
        fn=app_instance.chat,
        title=f"{app_instance.name} | Professional AI Assistant",
        description=f"Welcome! I am {app_instance.name}'s career agent. I can answer questions about her experience, project history, or record your contact details to stay in touch.",
        type="messages",
        examples=["Tell me about your experience with Snowflake.", "How do I get in touch with you?", "What is your background in dbt?"],
        cache_examples=False,
    )
    demo.launch()

if __name__ == "__main__":
    launch()