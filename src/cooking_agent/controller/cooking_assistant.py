
from pathlib import Path

from cooking_agent.recipe.recipe_manager import RecipeManager
from cooking_agent.controller.state_manager import RecipeStateManager
from cooking_agent.controller.navigation_controller import NavigationController
from cooking_agent.controller.voice_command_handler import VoiceCommandHandler

from cooking_agent.translation.translator import RecipeTranslator
from cooking_agent.speech.tts_engine import SarvamTTSEngine
from cooking_agent.speech.stt_engine import SarvamSTTEngine
from cooking_agent.speech.audio_player import AudioPlayer


class CookingAssistant:

    def __init__(
        self,
        recipe,
        source_language="en-IN",
        target_language="hi-IN",
        speaker="kavya_hi_conversational"
    ):
        self.recipe_manager = RecipeManager(recipe)

        self.source_language = source_language
        self.target_language = target_language
        self.speaker = speaker

        self.translator = RecipeTranslator()
        self.tts = SarvamTTSEngine()
        self.stt = SarvamSTTEngine()

        self.state_manager = RecipeStateManager(
            total_steps=self.recipe_manager.get_total_steps(),
            language=target_language
        )

        self.audio_player = AudioPlayer()
        self.command_handler = VoiceCommandHandler()

        self.audio_directory = Path("output/recipe_audio")
        self.audio_directory.mkdir(parents=True, exist_ok=True)

        self.translated_steps = []
        self.audio_files = []

        self.navigation = None

    def prepare_recipe(self):
        """
        Translate recipe instructions and generate
        one audio file for every translated step.
        """

        original_steps = self.recipe_manager.get_all_steps()

        self.translated_steps = self.translator.translate_steps(
            steps=original_steps,
            source_language=self.source_language,
            target_language=self.target_language
        )

        self.audio_files = []

        for index, step in enumerate(self.translated_steps, start=1):

            audio_path = self.audio_directory / f"step_{index}.wav"

            generated_file = self.tts.generate_audio(
                text=step,
                language=self.target_language,
                speaker=self.speaker,
                output_path=str(audio_path)
            )

            self.audio_files.append(generated_file)

            print(f"Generated audio for step {index}")

        self.navigation = NavigationController(
            recipe_manager=self.recipe_manager,
            state_manager=self.state_manager,
            instruction_steps=self.translated_steps
        )

        return {
            "recipe_name": self.recipe_manager.get_recipe_name(),
            "total_steps": len(self.translated_steps),
            "audio_files": self.audio_files
        }

    def start_recipe(self):
        """
        Start the recipe and play its first instruction.
        """

        if self.navigation is None:
            raise RuntimeError("Prepare the recipe before starting")

        response = self.navigation.start_recipe()

        self._play_current_step()

        return response

    def _play_current_step(self):
        """
        Play audio corresponding to the current recipe step.
        """

        current_step = self.state_manager.current_step
        audio_path = self.audio_files[current_step - 1]

        return self.audio_player.play(audio_path)

    def execute_command(self, command_text):
        """
        Parse a text command and execute the corresponding action.
        """

        if self.navigation is None:
            raise RuntimeError("Prepare the recipe before executing commands")

        command = self.command_handler.parse_command(command_text)

        action = command["action"]
        count = command["count"]

        if action == "pause":

            if self.audio_player.is_playing():
                self.audio_player.pause()

            response = self.navigation.pause_recipe()

        elif action == "resume":

            response = self.navigation.resume_recipe()

            if self.audio_player.is_paused():
                self.audio_player.resume()

        elif action == "repeat":

            response = self.navigation.repeat_step()

            self.audio_player.stop()
            self._play_current_step()

        elif action == "next":

            response = self.navigation.next_step(count)

            self.audio_player.stop()

            if response.get("status") != "completed":
                self._play_current_step()

        elif action == "previous":

            response = self.navigation.previous_step(count)

            self.audio_player.stop()
            self._play_current_step()

        else:

            response = {
                "message": "Command not recognized",
                "status": self.state_manager.status,
                "current_step": self.state_manager.current_step
            }

        return {
            "command": command,
            "response": response
        }

    def execute_audio_command(self, audio_path, language="unknown"):
        """
        Transcribe a saved audio command and execute it.
        """

        transcription = self.stt.transcribe_audio(
            audio_path=audio_path,
            language=language
        )

        result = self.execute_command(
            transcription["transcript"]
        )

        return {
            "transcription": transcription,
            "execution": result
        }

    def shutdown(self):
        """
        Stop playback and release audio resources.
        """

        self.audio_player.shutdown()
