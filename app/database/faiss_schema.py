from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from app.database.db_connector import Database
from dotenv import load_dotenv
import os
import logging

load_dotenv()

logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class summarizedSchema:
    
    def __init__(self):
        
        """Generate the relevant schema according to the query"""
        self.database = Database()
    
    def relevant_schema(self, query: str) -> str:
        
        """Based on the query return the relevant schema"""
        try:
            self.embeddings = OpenAIEmbeddings(
                model="text-embedding-3-small",
                api_key=os.getenv("OPENAI_API_KEY")
                )
            
            schema_text = self.database.get_schema_info()
            # print(f"Schema Text: {schema_text}")

            if not schema_text:
                raise ValueError("Schema text is empty or None. Ensure `get_schema_text()` returns a valid schema.")
            
            self.vector_db = FAISS.from_texts([schema_text], self.embeddings)
            result = self.vector_db.similarity_search(query, k=5)
            return result
        except Exception as e:
            logging.error(f"Cannot store in vector database..{e}")
            return None


# if __name__ == "__main__":
#     new_text = summarizedSchema()
#     query = "give me the name of the products"
#     results = new_text.relevant_schema(query)
#     print(f"here is the relevant schema...{results}")