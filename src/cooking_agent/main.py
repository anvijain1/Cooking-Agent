
from cooking_agent.speech.tts_engine import SarvamTTSEngine


tts = SarvamTTSEngine()

text = "आलू अच्छी तरह धो लें और छील लें।"

audio_file = tts.generate_audio(
    text=text,
    language="hi-IN",
    speaker="kavya_hi_conversational",
    output_path="output/hindi_step.wav"
)

print("Text:", text)
print("Audio generated successfully!")
print("Audio file:", audio_file)
