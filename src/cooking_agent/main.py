
from cooking_agent.controller.voice_command_handler import (
    VoiceCommandHandler
)


def main():
    handler = VoiceCommandHandler()

    test_commands = [
        "Pause",
        "Resume",
        "Repeat",
        "Next step",
        "Next 2 steps",
        "Go back two steps",
        "अगला कदम",
        "दो कदम आगे",
        "पुढची पायरी",
        "दोन पायऱ्या पुढे जा",
        "थांबा",
        "पुन्हा सांगा",
        "random sentence"
    ]

    for command in test_commands:
        result = handler.parse_command(command)

        print(f"\nInput: {command}")
        print(f"Parsed: {result}")


if __name__ == "__main__":
    main()
