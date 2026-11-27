
from pathlib import Path
import pygame


class AudioPlayer:
    def __init__(self):
        """
        Initialize the audio playback system.
        """
        if not pygame.mixer.get_init():
            pygame.mixer.init()

        self.paused = False
        self.current_file = None

    def play(self, audio_path):
        """
        Play an audio file without blocking the program.
        """
        file_path = Path(audio_path)

        if not file_path.exists():
            raise FileNotFoundError(
                f"Audio file not found: {file_path}"
            )

        if not file_path.is_file():
            raise ValueError("The audio path must point to a file")

        pygame.mixer.music.stop()
        pygame.mixer.music.load(str(file_path))
        pygame.mixer.music.play()

        self.current_file = str(file_path)
        self.paused = False

        return {
            "message": "Audio playback started",
            "file": self.current_file,
            "status": "playing"
        }

    def pause(self):
        """
        Pause the currently playing audio.
        """
        if not self.is_playing():
            raise RuntimeError("No audio is currently playing")

        pygame.mixer.music.pause()
        self.paused = True

        return {
            "message": "Audio paused",
            "status": "paused"
        }

    def resume(self):
        """
        Resume audio from its paused position.
        """
        if not self.paused:
            raise RuntimeError("Audio is not paused")

        pygame.mixer.music.unpause()
        self.paused = False

        return {
            "message": "Audio resumed",
            "status": "playing"
        }

    def stop(self):
        """
        Stop audio playback and reset the player.
        """
        pygame.mixer.music.stop()
        self.paused = False
        self.current_file = None

        return {
            "message": "Audio stopped",
            "status": "stopped"
        }

    def is_playing(self):
        """
        Check whether audio is actively playing.
        """
        return (
            pygame.mixer.music.get_busy()
            and not self.paused
        )

    def is_paused(self):
        """
        Check whether audio is paused.
        """
        return self.paused

    def get_status(self):
        """
        Return the current playback status.
        """
        if self.paused:
            status = "paused"
        elif self.is_playing():
            status = "playing"
        else:
            status = "stopped"

        return {
            "status": status,
            "file": self.current_file
        }

    def shutdown(self):
        """
        Release the audio system when the application exits.
        """
        pygame.mixer.music.stop()
        pygame.mixer.quit()

        self.paused = False
        self.current_file = None
