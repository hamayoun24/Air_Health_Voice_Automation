import os
from app.database.faiss_schema import summarizedSchema 
from app.database.load_config import TOOLS_CFG
from langchain_openai import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from app.voice_processing.whisper_handler import whisperAI
from dotenv import load_dotenv
import logging


logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

load_dotenv()

class SqlQueryAgent:
    """Generates an SQL query based on a transcribed user input using LLM."""
    
    def __init__(self) -> None:
        self.llm = ChatOpenAI(
            model=TOOLS_CFG.omni_model,
            temperature=TOOLS_CFG.temperature,
            max_completion_tokens=TOOLS_CFG.max_tokens,
            openai_api_key=os.getenv("OPENAI_API_KEY")
        )
        
        self.schema_retriever = summarizedSchema() 
    
        self.prompt = PromptTemplate(
            input_variables=["query", "schema"],
            template=(
                "You are an AI SQL assistant that generates MySQL queries based on user requests.\n"
                "Database Schema:\n{schema}\n"
                "User request: {query}\n"
                "Generate only the MySQL query without any explanation, formatting, or markdown.\n"
                "Ensure the query is valid for MySQL. Do not include explanations, comments, or additional text."
            )
        )

    def generate_query(self, user_query: str) -> str:
        """Generate an SQL query using the database schema and user input."""
        try:
            relevant_schema = self.schema_retriever.relevant_schema(user_query)
            

            schema_text = "\n".join([doc.page_content for doc in relevant_schema]) if relevant_schema else "No relevant schema found."
            
            chain = self.prompt | self.llm | StrOutputParser()
            result = chain.invoke({"query": user_query, "schema": schema_text})
            # print(f"generated query is...{result}")
            return result
        except Exception as e:
            logging.error(f"Query generation terminated..{e}")
            raise RuntimeError(f"Cannot generate query...{e}")
            return None


# # ✅ Integration: WhisperAI → SQLQueryAgent
# if __name__ == "__main__":
#     # Step 1: Transcribe audio input
#     whisper = whisperAI()
#     file_path = "audio/audio_input.wav"
#     transcribed_text = whisper.transcribe_audio(file_path)
#     print(f"Transcribed Text:\n{transcribed_text}")

#     # transcribed_text = "give me the 10 names of the products"
#     sql_agent = SqlQueryAgent()
#     sql_query = sql_agent.generate_query(transcribed_text)

#     # Step 3: Output the generated SQL query
#     print(f"Generated SQL Query:\n{sql_query}")
