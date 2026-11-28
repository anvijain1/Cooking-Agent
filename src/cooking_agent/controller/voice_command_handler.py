
import re
import unicodedata


class VoiceCommandHandler:

    def __init__(self):

        self.command_phrases = {
            "pause": [
                "pause",
                "stop speaking",
                "रुको",
                "रुकिए",
                "आवाज़ बंद करो",
                "थांबा",
                "थांबवा",
                "आवाज बंद करा"
            ],

            "resume": [
                "resume",
                "continue",
                "जारी रखो",
                "फिर से शुरू करो",
                "शुरू करो",
                "पुन्हा सुरू करा",
                "सुरू करा",
                "पुढे चालू करा"
            ],

            "repeat": [
                "repeat",
                "say again",
                "फिर से बोलो",
                "दोबारा बताओ",
                "पुन्हा सांगा",
                "परत सांगा"
            ],

            "next": [
                "next",
                "अगला कदम",
                "अगली स्टेप",
                "कदम आगे",
                "दो कदम आगे",
                "पुढची पायरी",
                "पुढील पायरी",
                "पुढे जा",
                "पुढे चला",
                "पुढे"
            ],

            "previous": [
                "previous",
                "go back",
                "पीछे जाओ",
                "पिछला कदम",
                "मागे जा",
                "मागची पायरी",
                "मागील पायरी",
                "मागे"
            ]
        }

        self.number_words = {
            "one": 1,
            "two": 2,
            "three": 3,
            "four": 4,
            "five": 5,

            "एक": 1,
            "दो": 2,
            "तीन": 3,
            "चार": 4,
            "पांच": 5,
            "पाँच": 5,

            "दोन": 2,
            "पाच": 5
        }

    def _normalize_text(self, text):

        if not isinstance(text, str):
            raise TypeError("Command must be a string")

        text = unicodedata.normalize("NFC", text)
        text = text.lower().strip()

        devanagari_digits = "०१२३४५६७८९"

        for index, digit in enumerate(devanagari_digits):
            text = text.replace(digit, str(index))

        cleaned_text = []

        for char in text:
            if unicodedata.category(char).startswith("P"):
                cleaned_text.append(" ")
            else:
                cleaned_text.append(char)

        text = "".join(cleaned_text)

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    def _extract_count(self, text):

        match = re.search(r"\b\d+\b", text)

        if match:
            count = int(match.group())
        else:
            count = 1

            for word in text.split():
                if word in self.number_words:
                    count = self.number_words[word]
                    break

        if count < 1:
            raise ValueError("Step count must be positive")

        return count

    def parse_command(self, text):

        normalized_text = self._normalize_text(text)

        if not normalized_text:
            return {
                "action": "unknown",
                "count": None,
                "raw_text": text
            }

        for action in ["pause", "resume", "repeat"]:

            for phrase in self.command_phrases[action]:

                normalized_phrase = self._normalize_text(phrase)

                if normalized_phrase in normalized_text:
                    return {
                        "action": action,
                        "count": None,
                        "raw_text": text
                    }

        for action in ["next", "previous"]:

            for phrase in self.command_phrases[action]:

                normalized_phrase = self._normalize_text(phrase)

                if normalized_phrase in normalized_text:
                    return {
                        "action": action,
                        "count": self._extract_count(normalized_text),
                        "raw_text": text
                    }

        return {
            "action": "unknown",
            "count": None,
            "raw_text": text
        }
