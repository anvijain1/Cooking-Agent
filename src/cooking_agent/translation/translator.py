
import os

from dotenv import load_dotenv
from sarvamai import SarvamAI


class RecipeTranslator:

    def __init__(self):
        load_dotenv()

        api_key = os.getenv("SARVAM_API_KEY")

        if not api_key:
            raise ValueError(
                "SARVAM_API_KEY is missing. Add it to your .env file."
            )

        self.client = SarvamAI(
            api_subscription_key=api_key
        )

    def translate_step(
        self,
        text,
        source_language="hi-IN",
        target_language="mr-IN"
    ):

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Text to translate cannot be empty")

        if len(text) > 1000:
            raise ValueError(
                "A step exceeds Mayura's 1000-character input limit"
            )

        response = self.client.text.translate(
            input=text,
            source_language_code=source_language,
            target_language_code=target_language,
            model="mayura:v1",
            mode="modern-colloquial"
        )

        return response.translated_text

    def translate_steps(
        self,
        steps,
        source_language="hi-IN",
        target_language="mr-IN"
    ):

        if not isinstance(steps, list) or not steps:
            raise ValueError("Steps must be a non-empty list")

        translated_steps = []

        for step in steps:
            translated = self.translate_step(
                text=step,
                source_language=source_language,
                target_language=target_language
            )

            translated_steps.append(translated)

        return translated_steps
