
import time

from cooking_agent.controller.cooking_assistant import CookingAssistant
from cooking_agent.controller.navigation_controller import NavigationController


def main():
    recipe = {
        "name": "Masala Tea",
        "steps": [
            "Step 1",
            "Step 2",
            "Step 3"
        ]
    }

    assistant = CookingAssistant(recipe=recipe)

    try:
        # Reuse existing audio files. No API calls.
        assistant.audio_files = [
            "output/recipe_audio/step_1.wav",
            "output/recipe_audio/step_2.wav",
            "output/recipe_audio/step_3.wav"
        ]

        assistant.navigation = NavigationController(
            recipe_manager=assistant.recipe_manager,
            state_manager=assistant.state_manager,
            instruction_steps=["Step 1", "Step 2", "Step 3"]
        )

        # Test 1: Start
        print("\nTEST 1: Start recipe")
        print(assistant.start_recipe())
        time.sleep(1)
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

        # Test 2: Pause
        print("\nTEST 2: Pause")
        print(assistant.execute_command("pause"))
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

        # Test 3: Resume
        print("\nTEST 3: Resume")
        print(assistant.execute_command("resume"))
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

        # Test 4: Next step
        print("\nTEST 4: Next step")
        print(assistant.execute_command("next"))
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

        # Test 5: Repeat current step
        print("\nTEST 5: Repeat")
        print(assistant.execute_command("repeat"))
        print("Audio:", assistant.audio_player.get_status())
        print("Recipe:", assistant.state_manager.get_state())

    finally:
        assistant.shutdown()


if __name__ == "__main__":
    main()
