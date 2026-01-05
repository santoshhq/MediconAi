import logging
from pydub import AudioSegment
import speech_recognition as sr
from io import BytesIO
import dotenv
dotenv.load_dotenv()
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
def record_audio(filepath, timeout=20, phrase_time_limit=None):
    """THis method records audio from microphone and saves it as mp3 file"""
    recognizer=sr.Recognizer()
    try:
        with sr.Microphone() as source:
            logging.info("Adjusting the noise ")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            logging.info("Recording audio...")
            audio_data=recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            logging.info("Recording complete.")
            wav_data=audio_data.get_wav_data()
            audio_segment=AudioSegment.from_file(BytesIO(wav_data), format="wav")
            audio_segment.export(filepath, format="mp3", bitrate="128k")
            logging.info(f"Audio saved to {filepath}")
            return filepath
    except Exception as e:
        logging.error(f"Error recording audio: {e}")
    

#step 2 transcribe audio to text
from groq import Groq
import os
def stt_model(speech_file):
   client = Groq(api_key=os.getenv("Groq_API_Key") )
   with open(speech_file, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
        file=audio_file,
        model="whisper-large-v3",
        response_format="text"
       )
        logging.info("Transcription complete.")
        return transcript
   


