import pyttsx3


class TextToSpeech:

    def __init__(self):

        self.rate = 175
        self.volume = 1.0

        self.voice_id = self._find_voice()

    def _find_voice(self):

        engine = pyttsx3.init("sapi5")

        voices = engine.getProperty("voices")

        selected_voice = None

        if voices:

            selected_voice = voices[0]

            for voice in voices:

                name = voice.name.lower()

                if (
                    "david" in name
                    or "mark" in name
                    or "english" in name
                ):

                    selected_voice = voice
                    break

        engine.stop()

        if selected_voice:
            return selected_voice.id

        return None

    def speak(self, text):

        if not text:
            return

        print(f"🔊 JARVIS: {text}")

        engine = None

        try:

            # Create a fresh SAPI5 engine
            # for every response.
            engine = pyttsx3.init("sapi5")

            engine.setProperty(
                "rate",
                self.rate
            )

            engine.setProperty(
                "volume",
                self.volume
            )

            if self.voice_id:

                engine.setProperty(
                    "voice",
                    self.voice_id
                )

            engine.say(text)

            engine.runAndWait()

            engine.stop()

        except Exception as e:

            print(
                f"TTS ERROR: {e}"
            )

        finally:

            engine = None