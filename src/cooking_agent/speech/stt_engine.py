
import os
from pathlib import Path

from dotenv import load_dotenv
from sarvamai import SarvamAI


class SarvamSTTEngine:
    def __init__(self):
        load_dotenv()

        api_key = os.getenv("SARVAM_API_KEY")

        if not api_key:
            raise ValueError("SARVAM_API_KEY is missing")

        self.client = SarvamAI(
            api_subscription_key=api_key
        )

        self.model = "saaras:v4"

    def transcribe_audio(
        self,
        audio_path,
        language="unknown"
    ):
        """
        Convert an audio file into text.
        """

        file_path = Path(audio_path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"Audio file not found: {file_path}"
            )

        if not file_path.is_file():
            raise ValueError("Audio path must point to a file")

        if file_path.stat().st_size == 0:
            raise ValueError("Audio file is empty")

        with open(file_path, "rb") as audio_file:
            response = self.client.speech_to_text.transcribe(
                file=audio_file,
                model=self.model,
                mode="transcribe",
                language_code=language
            )

        return {
            "transcript": response.transcript,
            "language": response.language_code
        }
