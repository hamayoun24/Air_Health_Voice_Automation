from app.database.sql_executer import ExecuteEngine
from app.voice_processing.llm_handler import SqlQueryAgent
from app.database.load_config import TOOLS_CFG
from openai import OpenAI
import os
import logging

# Logging Configuration
logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# OpenAI Client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Chat:
    def __init__(self):
        """Generate SQL queries based on text input and return summarized results."""
        self.executer = ExecuteEngine()
        self.agent = SqlQueryAgent()
    
    def summarize_response(self, query: str, sql_result: str) -> str:
        """Summarizes the SQL query result into a human-friendly response using OpenAI."""
        try:
            if not sql_result:
                return "No relevant information found."

            prompt = f"""
            Query: {query}
            SQL Result: {sql_result}
            Provide a short and human-friendly response.
            """
            messages = [
                {"role": "system", "content": "You are an AI assistant that converts database query results into natural language responses"},
                {"role": "user", "content": f"Summarize the following sql query results:\n{prompt}"}
            ]
            response = client.chat.completions.create(
                model=TOOLS_CFG.output_llm,
                messages=messages,
                max_tokens=300,
                temperature=TOOLS_CFG.output_llm_temp
            )

            return response.choices[0].message.content.strip() 
        except Exception as e:
            logging.error(f"Summarization error: {e}")
            return "I'm unable to summarize the response at the moment."

    def chat_input(self, text_input: str) -> str:
        """Accepts text input, generates SQL query results, and returns a summarized response."""
        try:
            question = self.agent.generate_query(text_input)
            raw_response = self.executer.query_executor(question)
            summarized_response = self.summarize_response(text_input, raw_response)
            
            logging.info(f"User Input: {text_input}")
            logging.info(f"SQL Query Response: {raw_response}")
            logging.info(f"Summarized Response: {summarized_response}")

            return summarized_response
        except Exception as e:
            logging.error(f"Error processing input: {e}")
            return "Error processing request."

# Example Usage
# if __name__ == "__main__":
#     chat = Chat()
#     query = "Give me the top 10 products"
#     result = chat.chat_input(query)
#     print(f"Summarized Query Result: {result}")
