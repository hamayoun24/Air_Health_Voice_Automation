from langchain_community.utilities import SQLDatabase
from app.voice_processing.llm_handler import SqlQueryAgent
from app.database.load_config import TOOLS_CFG
import os
import logging

logging.basicConfig(
    filename="sql_agent.log", 
    level=logging.INFO, 
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class ExecuteEngine:
    def __init__(self):
        """Initialize the execution engine with SQLDatabase and agent."""
        self.agent = SqlQueryAgent()


        self.database = SQLDatabase.from_uri(
            TOOLS_CFG.database_url
        )

    def query_executor(self, query: str):
        """Generate an SQL query and execute it on the MySQL database."""
        try:

            generated_query = self.agent.generate_query(query)
            logging.info(f"Generated SQL Query: {generated_query}")


            data = self.database.run(generated_query)
            logging.info("Query executed successfully.")

            return data

        except Exception as e:
            logging.error(f"Query execution failed: {e}")
            raise ValueError(f"Execution failed: {e}")




# if __name__ == "__main__":
#     executor = ExecuteEngine()
#     query = "give me the 10 names of the products"
#     result = executor.query_executor(query)
#     print(f"Query Result: {result}")
