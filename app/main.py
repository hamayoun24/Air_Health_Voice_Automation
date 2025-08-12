from app.database.sql_executer import ExecuteEngine
from app.voice_processing.whisper_handler import whisperAI
from app.voice_processing.audio_cm import voiceCommands  
from app.database.load_config import TOOLS_CFG
from openai import OpenAI
import os
import logging

# Logging Configuration
logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

# OpenAI Client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class VoiceAssistant:
    def __init__(self):
        """Handles voice commands, executes SQL queries, and returns summarized results."""
        self.executer = ExecuteEngine()
        self.whisper = whisperAI()
        self.recorder = voiceCommands()
    
    def summarize_response(self, query: str, sql_result: str) -> str:
        """Summarizes the SQL query result into a human-friendly response using OpenAI."""
        try:
            if not sql_result:
                return "No relevant information found."

            prompt = f"""
            You are an AI assistant that converts database query results into natural language responses.
            Query: {query}
            SQL Result: {sql_result}
            Provide a short and human-friendly response.
            """

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}],
                max_tokens=300,
                temperature=0.7
            )

            return response.choices[0].message.content.strip()
        except Exception as e:
            logging.error(f"Summarization error: {e}")
            return "I'm unable to summarize the response at the moment."

    def assistant(self):
        """Records voice, transcribes it, executes SQL query, and returns a summarized response."""
        try:
            self.recorder.capture_audio()
            question = self.whisper.transcribe_audio(TOOLS_CFG.audio_file)
            raw_response = self.executer.query_executor(question)
            summarized_response = self.summarize_response(question, raw_response)

            logging.info(f"User Voice Input: {question}")
            logging.info(f"SQL Query Response: {raw_response}")
            logging.info(f"Summarized Response: {summarized_response}")

            return question, summarized_response
        except Exception as e:
            logging.error(f"Error processing voice input: {e}")
            return "Error processing request.", str(e)

# Example Usage
# if __name__ == "__main__":
#     voice_assistant = VoiceAssistant()
#     voice_query, result = voice_assistant.assistant()
#     print(f"Summarized Voice Query Result: {result}")
