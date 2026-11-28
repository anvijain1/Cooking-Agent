
import time
import wave

from cooking_agent.controller.cooking_assistant import CookingAssistant
from cooking_agent.controller.navigation_controller import NavigationController


def main():
    recipe = {
        "name": "Masala Tea",
        "steps": ["Step 1", "Step 2", "Step 3"]
    }

    assistant = CookingAssistant(recipe=recipe)

    try:
        assistant.audio_files = [
            "output/recipe_audio/step_1.wav",
            "output/recipe_audio/step_2.wav",
            "output/recipe_audio/step_3.wav"
        ]

        assistant.navigation = NavigationController(
            assistant.recipe_manager,
            assistant.state_manager,
            ["Step 1", "Step 2", "Step 3"]
        )

        audio_file = assistant.audio_files[0]

        with wave.open(audio_file, "rb") as wav:
            duration = wav.getnframes() / float(wav.getframerate())

        print("Audio duration:", round(duration, 2), "seconds")

        print("\nTEST 1: Start recipe")
        assistant.start_recipe()

        print("\nWaiting for audio to finish...")
        time.sleep(duration + 1)

        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

        print("\nTEST 2: Pause after audio finishes")
        print(assistant.execute_command("pause"))
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

        print("\nTEST 3: Resume after audio finishes")
        print(assistant.execute_command("resume"))
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

    finally:
        assistant.shutdown()


if __name__ == "__main__":
    main()
