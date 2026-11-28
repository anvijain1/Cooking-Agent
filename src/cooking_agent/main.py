
from cooking_agent.speech.stt_engine import SarvamSTTEngine


def main():
    stt = SarvamSTTEngine()

    print("\nTranscribing Marathi audio...")

    result = stt.transcribe_audio(
        audio_path="output/marathi_step.wav",
        language="mr-IN"
    )

    print("\nTranscription result:")
    print("Text:", result["transcript"])
    print("Detected language:", result["language"])


if __name__ == "__main__":
    main()
