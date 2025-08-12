import os
import yaml
from dotenv import load_dotenv
from pyprojroot import here


load_dotenv()

class LoadToolsConfig:
    def __init__(self) -> None:
        """Load configuration from YAML and environment variables."""


        config_path = here("config/config.yml")
        with open(config_path, "r") as cfg:
            app_config = yaml.load(cfg, Loader=yaml.FullLoader)

        os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
        os.environ["DATABASE_URL"] = os.getenv("DATABASE_URL", app_config["database"]["db_url"])
        

        
        self.database_url = os.environ["DATABASE_URL"]
        self.audio_file = app_config["audio"]["dir"]
        self.voice_model = app_config["voice"]["model"]
        self.structured_model = app_config["structured_output"]["model1"]
        self.omni_model = app_config["structured_output"]["model2"]
        self.temperature = app_config["structured_output"]["temperature"]
        self.max_tokens = app_config["structured_output"]["max_tokens"]
        self.output_llm = app_config["secondary_llm"]["model"]
        self.output_llm_temp = app_config["secondary_llm"]["temperature"]
        

TOOLS_CFG = LoadToolsConfig()
