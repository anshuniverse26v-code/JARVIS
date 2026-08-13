class VoiceController:

    def __init__(
        self,
        speech_to_text,
        text_to_speech,
        router,
        brain
    ):

        self.stt = speech_to_text
        self.tts = text_to_speech
        self.router = router
        self.brain = brain

        self.wake_word = "jarvis"

        self.running = True

    def remove_wake_word(self, text):

        text = text.lower().strip()

        if self.wake_word not in text:
            return None

        command = text.replace(
            self.wake_word,
            "",
            1
        ).strip()

        return command

    def process_command(self, command):

        if not command:

            self.tts.speak(
                "Yes?"
            )

            return

        if command in [
            "exit",
            "shutdown",
            "shut down",
            "quit"
        ]:

            self.tts.speak(
                "Shutting down."
            )

            self.running = False

            return

        print(
            f"\n🎤 Command: {command}"
        )

        # --------------------------------------
        # EXISTING TOOLS
        # --------------------------------------

        tool_response = self.router.route(
            command
        )

        if tool_response:

            self.tts.speak(
                tool_response
            )

            return

        # --------------------------------------
        # NORMAL AI
        # --------------------------------------

        response = self.brain.think(
            command
        )

        self.tts.speak(
            response
        )

    def start(self):

        print()
        print("=" * 50)
        print("       J.A.R.V.I.S VOICE MODE")
        print("=" * 50)
        print(
            "JARVIS: Voice system online."
        )
        print(
            "JARVIS: Say 'Jarvis' followed by a command."
        )
        print(
            "JARVIS: Say 'Jarvis shutdown' to stop."
        )
        print()

        self.stt.calibrate()

        while self.running:

            try:

                text = self.stt.listen()

                if not text:
                    continue

                print(
                    f"👂 Heard: {text}"
                )

                command = self.remove_wake_word(
                    text
                )

                # No "Jarvis" → ignore
                if command is None:

                    continue

                self.process_command(
                    command
                )

            except KeyboardInterrupt:

                self.running = False

                print(
                    "\nJARVIS: Voice mode stopped."
                )

            except Exception as e:

                print(
                    f"\nJARVIS VOICE ERROR: {e}"
                )