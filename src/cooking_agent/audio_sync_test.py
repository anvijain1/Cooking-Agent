
import time
from pathlib import Path

from cooking_agent.speech.audio_player import AudioPlayer


def main():
    player = AudioPlayer()

    step_1 = Path("output/recipe_audio/step_1.wav")
    step_2 = Path("output/recipe_audio/step_2.wav")

    try:
        # Test 1: Start playback
        print("\nTEST 1: Play audio")
        print(player.play(step_1))
        time.sleep(1)
        print("Status:", player.get_status())

        # Test 2: Pause playback
        print("\nTEST 2: Pause audio")
        print(player.pause())
        time.sleep(1)
        print("Status:", player.get_status())

        # Test 3: Resume playback
        print("\nTEST 3: Resume audio")
        print(player.resume())
        time.sleep(1)
        print("Status:", player.get_status())

        # Test 4: Play another file while audio is playing
        print("\nTEST 4: Switch to next audio")
        print(player.play(step_2))
        time.sleep(1)
        print("Status:", player.get_status())

        # Test 5: Stop playback
        print("\nTEST 5: Stop audio")
        print(player.stop())
        print("Status:", player.get_status())

    finally:
        player.shutdown()


if __name__ == "__main__":
    main()
