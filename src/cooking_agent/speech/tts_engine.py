
import os
from pathlib import Path

from dotenv import load_dotenv
from sarvamai import SarvamAI
from sarvamai.play import save


class SarvamTTSEngine:

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("SARVAM_API_KEY")

        if not api_key:
            raise ValueError("SARVAM_API_KEY is missing")

        self.client = SarvamAI(
            api_subscription_key=api_key
        )

        self.model = "bulbul:v4-flash"

    def generate_audio(
        self,
        text,
        language="hi-IN",
        speaker="kavya_hi_conversational",
        output_path="output/audio.wav"
    ):

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text cannot be empty")

        if len(text) > 2500:
            raise ValueError("Text exceeds the 2500-character limit")

        response = self.client.text_to_speech.convert(
            text=text,
            model=self.model,
            language_code=language,
            speaker=speaker,
            pace=0.95
        )

        output_file = Path(output_path)
        output_file.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        save(response, str(output_file))

        return str(output_file)
