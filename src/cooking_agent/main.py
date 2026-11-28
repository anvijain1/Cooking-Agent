
from cooking_agent.controller.cooking_assistant import CookingAssistant


def main():

    recipe = {
        "name": "Masala Tea",
        "steps": [
            "Boil two cups of water in a pan.",
            "Add tea leaves, sugar and crushed ginger.",
            "Add milk and simmer for three minutes."
        ]
    }

    assistant = CookingAssistant(
        recipe=recipe,
        source_language="en-IN",
        target_language="hi-IN",
        speaker="kavya_hi_conversational"
    )

    try:
        # Step 1: Translate and generate audio for all steps.
        print("\nPreparing recipe...")

        preparation = assistant.prepare_recipe()

        print("\nRecipe prepared:")
        print(preparation)

        # Step 2: Start the recipe.
        print("\nStarting recipe...")

        print(assistant.start_recipe())

        # Step 3: Test navigation commands using text.
        # This isolates navigation integration from STT.
        test_commands = [
            "Next step",
            "Previous step",
            "Next 2 steps",
            "Next step",
            "Previous step",
            "Unknown command"
]

        for command in test_commands:

            print(f"\nCommand: {command}")

            result = assistant.execute_command(command)

            print("Result:", result)

        # Step 4: Generate a saved Hindi voice command.
        print("\nGenerating a voice command recording...")

        command_audio = assistant.tts.generate_audio(
            text="अगला कदम",
            language="hi-IN",
            speaker="kavya_hi_conversational",
            output_path="output/commands/next_step.wav"
        )

        # Step 5: Send the recording through STT and execute it.
        print("\nRecognizing and executing voice command...")

        result = assistant.execute_audio_command(
            audio_path=command_audio,
            language="hi-IN"
        )

        print("Voice command result:", result)

    finally:
        assistant.shutdown()


if __name__ == "__main__":
    main()
