import speech_recognition as sr
from dotenv import load_dotenv
from app.database.load_config import TOOLS_CFG
load_dotenv()
import logging


logging.basicConfig(filename="sql_agent.log", level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")

class voiceCommands:
    
    def __init__(self) -> None:
        """Voice commands will be monitored here. All the audio will be captured."""
        
    def capture_audio(self, timeout: int = 10, phrase_time_limit: int = 30) -> None:
        """This function will capture the audio and save it into the (.wav) file."""
        try:
            recognizer = sr.Recognizer()
            with sr.Microphone() as source:
                print(f"....Listening")
                
                audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                
                with open(TOOLS_CFG.audio_file, "wb") as f:
                    f.write(audio.get_wav_data())
                
                print(f"Audio saved as {TOOLS_CFG.audio_file}..")
        except Exception as e:
            raise ValueError(f"Can't hear whatever you are saying..{e}")

# if __name__ == "__main__":
#     audio = voiceCommands()
#     audio.capture_audio()
