from text_to_speech import TextToSpeech


def main():

    speaker = TextToSpeech()

    speaker.speak(
        "Hello. I am JARVIS. "
        "Voice system is now online."
    )


if __name__ == "__main__":
    main()