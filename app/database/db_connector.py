from langchain_community.utilities.sql_database import SQLDatabase
from app.database.load_config import TOOLS_CFG
import logging


logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


class Database:
    def __init__(self):
        """Initialize the database connection using the loaded config."""
        self.db = SQLDatabase.from_uri(TOOLS_CFG.database_url)
    

    def get_schema_info(self) -> list:
        """Extract database schema information as text."""
        try:
            schema_info = self.db.get_table_info()
            return schema_info  
        except Exception as e:
            logging.error(f"Database connection failed: {e}")
            print(f"Error fetching schema: {e}")
            return ""

    # def get_schema_text(self):
    #     """Test the database connection and print schema information."""
    #     try:
    #         text = self.get_schema_info()
    #         print(f"Successfully connected. Database schema:\n{text}")
    #     except Exception as e:
    #         print(f"Database connection failed: {e}")


# if __name__ == "__main__":
#     db_instance = Database()
#     db_instance.schema_text()

#     db_schema_text = db_instance.get_schema_info()
#     print(f"Schema for LLM Prompt:\n{len(db_schema_text)}")
