import os
from app.database.load_config import TOOLS_CFG
from openai import OpenAI
from dotenv import load_dotenv
import logging


logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

load_dotenv()

class whisperAI:
    
    def __init__(self) -> None:
        
        """
        For the transcription of the audio recorded in the .wav file.
        this will used for the getting the Structure user command..
        
        """
    
    def transcribe_audio(self, audio_file : str):
        
        try:
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
            with open(TOOLS_CFG.audio_file, "rb") as audio_file:
                transcription = client.audio.transcriptions.create(
                    model=TOOLS_CFG.voice_model,
                    file=audio_file
                )
                return transcription.text
        except Exception as e:
            raise ValueError(f"Cannot read file...{e}")
        

# if __name__ == "__main__":
#     text = whisperAI()
#     file = "audio/audio_input.wav"
#     info = text.transcribe_audio(file)
#     print(f"text...{info}")