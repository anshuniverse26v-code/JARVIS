import speech_recognition as sr


class SpeechToText:

    def __init__(self):

        self.recognizer = sr.Recognizer()

        self.recognizer.energy_threshold = 300

        self.recognizer.dynamic_energy_threshold = True

        self.recognizer.pause_threshold = 0.8

        self.microphone = sr.Microphone()

        self.calibrated = False

    def calibrate(self):

        if self.calibrated:
            return

        print(
            "🎧 Calibrating microphone..."
        )

        with self.microphone as source:

            self.recognizer.adjust_for_ambient_noise(
                source,
                duration=1
            )

        self.calibrated = True

        print(
            "🎧 Microphone ready."
        )

    def listen(self):

        self.calibrate()

        with self.microphone as source:

            try:

                audio = self.recognizer.listen(
                    source,
                    timeout=None,
                    phrase_time_limit=10
                )

            except Exception as e:

                print(
                    f"Microphone error: {e}"
                )

                return None

        try:

            text = self.recognizer.recognize_google(
                audio
            )

            return text.strip()

        except sr.UnknownValueError:

            return None

        except sr.RequestError as e:

            print(
                f"Speech recognition error: {e}"
            )

            return None

        except Exception as e:

            print(
                f"Speech processing error: {e}"
            )

            return None