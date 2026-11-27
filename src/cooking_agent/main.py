
from cooking_agent.speech.tts_engine import SarvamTTSEngine

tts = SarvamTTSEngine()

text = "कांदे बारीक चिरून घ्या. कढईत तेल गरम करा. मसाले घाला आणि व्यवस्थित ढवळा."

audio_file = tts.generate_audio(
    text=text,
    language="mr-IN",
    speaker="ishita_mr_conversational",
    output_path="output/marathi_step.wav"
)

print("Marathi audio generated successfully!")
print("Audio file:", audio_file)
