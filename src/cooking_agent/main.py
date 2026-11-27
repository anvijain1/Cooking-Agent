
import time

from cooking_agent.speech.audio_player import AudioPlayer


def main():
    player = AudioPlayer()

    try:
        print("\nStarting audio...")
        print(player.play("output/marathi_step.wav"))

        time.sleep(3)

        print("\nPausing audio...")
        print(player.pause())

        time.sleep(2)

        print("\nResuming audio...")
        print(player.resume())

        # Wait until playback finishes.
        while player.is_playing():
            time.sleep(0.2)

        print("\nPlayback finished.")
        print(player.get_status())

    finally:
        player.shutdown()


if __name__ == "__main__":
    main()
