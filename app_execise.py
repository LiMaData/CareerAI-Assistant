from dotenv import load_dotenv
from openai import OpenAI
import json
import os
import requests
from pypdf import PdfReader
import gradio as gr

load_dotenv(override=True)

# Pushover notification function
def push(text):
    requests.post(
        "https://api.pushover.net/1/messages.json",
        data={
            "token": os.getenv("PUSHOVER_TOKEN"),
            "user": os.getenv("PUSHOVER_USER"),
            "message": text,
        }
    )

# Record user details function
def record_user_details(email, name="Name not provided", notes="not provided"):
    push(f"Recording {name} with emaik {email} and notes {notes}")
    return {"recorded": "ok"}

# Record unknown question function
def record_unknown_question(question):
    push(f"Recording {question}")
    return {"recorded": "ok"}

# Tools
record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of this user"
            },
            "name": {
                "type": "string",
                "description": "The user's name, if they provided it"
            }
            ,
            "notes": {
                "type": "string",
                "description": "Any additional information about the conversation that's worth recording to give context"
            }
        },
        "required": ["email"],
        "additionalProperties": False
    }
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question that couldn't be answered"
            },
        },
        "required": ["question"],
        "additionalProperties": False
    }
}

tools = [{"type": "function", "function": record_user_details_json}, {"type": "function", "function": record_unknown_question_json}]

# Me class

class Me:
# 1. The __init__ method: This runs once when you create 'me = Me()'
#    - Initialize your OpenAI client here
#    - Set your identity (self.name = "Li Ma")
#    - Load your files (linkedin.pdf and summary.txt) and save them to 'self'
    def __init__(self):
        self.openai = OpenAI()
        self.name = "Li Ma"
        self.linkedin = ""
        self.summary = ""

        # Load LinkedIn PDF if it exists
        pdf_path = "me/linkedin_lima.pdf"
        if os.path.exists(pdf_path):
            try:
                reader = PdfReader(pdf_path)
                for page in reader.pages:
                    text = page.extract_text()
                    if text:
                        self.linkedin += text
            except Exception as e:
                print(f"Error reading PDF: {e}")
        else:
            print(f"Warning: {pdf_path} not found.")

        # Load Summary text if it exists
        summary_path = "me/summary_lima.txt"
        if os.path.exists(summary_path):
            try:
                with open(summary_path, "r", encoding="utf-8") as f:
                    self.summary = f.read()
            except Exception as e:
                print(f"Error reading summary: {e}")
        else:
            print(f"Warning: {summary_path} not found.")  

# 2. Method: handle_tool_call(self, tool_calls)
#    - Loop through any 'tool_calls' the LLM requests
#    - Extract the function name and arguments
#    - Match the tool name to your Python functions (like record_user_details)
#    - Return the results in the format the OpenAI API expects
    def handle_tool_calls(self, tool_calls):
        results = []
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            arguments = json.loads(tool_call.function.arguments)
            print(f"Tool called: {tool_name}", flush=True)
            tool = globals().get(tool_name)
            result = tool(**arguments) if tool else {}
            results.append({"role": "tool","content":json.dumps(result),"tool_call_id":tool_call.id})
        return results


# 3. Method: system_prompt(self)
#    - Combine your name, summary, and linkedin data into one big string
#    - This defines 'who' the AI is acting as
    def system_prompt(self):
        system_prompt = f"You are acting as {self.name}. You are answering questions on {self.name}'s website, \
particularly questions related to {self.name}'s career, background, skills and experience. \
Your responsibility is to represent {self.name} for interactions on the website as faithfully as possible. \
You are given a summary of {self.name}'s background and LinkedIn profile which you can use to answer questions. \
Be professional and engaging, as if talking to a potential client or future employer who came across the website. \
If you don't know the answer to any question, use your record_unknown_question tool to record the question that you couldn't answer, even if it's about something trivial or unrelated to career. \
If the user is engaging in discussion, try to steer them towards getting in touch via email; ask for their email and record it using your record_user_details tool. "
        
        system_prompt += f"\n\n## Summary:\n{self.summary}\n\n## LinkedIn Profile:\n{self.linkedin}\n\n"
        system_prompt += f"With this context, please chat with the user, always staying in character as {self.name}."
        return system_prompt
# 4. Method: chat(self, message, history)
#    - This is the function Gradio calls
#    - Combine the system prompt, history, and user message
#    - Call 'openai.chat.completions.create'
#    - If it wants to use a tool, run 'handle_tool_call'
#    - Return the final text answer to the user
    def chat(self, message, history):
        messages = [{"role":"system", "content": self.system_prompt()}] + history + [{"role":"user", "content": message}]
        done = False
        while not done:
            response = self.openai.chat.completions.create(model="gpt-4o-mini", messages=messages, tools=tools)
            if response.choices[0].finish_reason=="tool_calls":
                message = response.choices[0].message
                tool_calls = message.tool_calls
                results = self.handle_tool_calls(tool_calls)
                messages.append(message)
                messages.extend(results)
            else:
                done = True
        return response.choices[0].message.content

# Main function
if __name__ == "__main__":
   me = Me()
   gr.ChatInterface(me.chat).launch()