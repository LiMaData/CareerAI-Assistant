import os
import json
from openai import OpenAI
from database_manager import DatabaseManager
from tools import tools_schema, record_unknown_question, push_notification

class CareerAI:
    def __init__(self):
        self.client = OpenAI()
        self.db = DatabaseManager()
        self.model = "gpt-4o-mini" # Fast & Cheap for drafting
        self.eval_model = "gpt-4o"  # Smart & Strict for judging
        self.persona_name = "Li Ma"
        
        # Initialize RAG with current docs
        self.db.index_documents([
            "me/linkedin_lima.txt", 
            "me/summary.txt"
        ])

    def research(self, query):
        """Research phase: Check SQL and RAG."""
        # 1. Check SQL for previous human answers
        sql_answer = self.db.get_from_sql(query)
        if sql_answer:
            return f"[SOURCE: SQL DB] {sql_answer}"
        
        # 2. Check RAG for LinkedIn/Resume info
        rag_context = self.db.search_rag(query)
        return f"[SOURCE: RAG] {rag_context}"

    def evaluate_response(self, query, response):
        """Evaluation phase: Agentic check for quality."""
        eval_prompt = f"""
        Role: Senior Evaluator for {self.persona_name}.
        Input Query: {query}
        Proposed Response: {response}
        
        Task: 
        1. Does the response convey 'I don't know' or similar uncertainty?
        2. Is it professional?
        
        Return ONLY a JSON object: 
        {{ "status": "APPROVED" | "REJECTED", "reason": "...", "needs_human": true | false }}
        """
        eval_res = self.client.chat.completions.create(
            model=self.eval_model,
            messages=[{"role": "system", "content": eval_prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(eval_res.choices[0].message.content)

    def chat(self, user_message, history):
        # 1. Research
        context = self.research(user_message)
        
        # 2. Draft Response
        system_prompt = f"""
        You are {self.persona_name}. A high-performance AI professional.
        Use the following context to answer: {context}
        If you cannot answer accurately, use the record_unknown_question tool.
        Always stay in character.
        """
        
        messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": user_message}]
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            tools=tools_schema
        )
        
        choice = response.choices[0]
        
        # Handle Tool Calls
        if choice.finish_reason == "tool_calls":
            tool_calls = choice.message.tool_calls
            for tc in tool_calls:
                args = json.loads(tc.function.arguments)
                if tc.function.name == "record_unknown_question":
                    return record_unknown_question(args['question'])
        
        final_content = choice.message.content
        
        # 3. Agentic Evaluation
        evaluation = self.evaluate_response(user_message, final_content)
        if evaluation['status'] == "REJECTED" or evaluation['needs_human']:
             return record_unknown_question(user_message)

        return final_content

ai = CareerAI()
