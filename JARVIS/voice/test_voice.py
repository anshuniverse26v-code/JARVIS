from speech_to_text import SpeechToText


def main():

    voice = SpeechToText()

    print("=" * 50)
    print("        JARVIS VOICE TEST")
    print("=" * 50)

    text = voice.listen()

    if text:

        print(
            f"\nYou said: {text}"
        )

    else:

        print(
            "\nNo speech detected."
        )


if __name__ == "__main__":
    main()