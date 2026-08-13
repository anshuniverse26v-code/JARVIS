from brain.brain import JarvisBrain
from brain.router import IntentRouter
from tools.registry import ToolRegistry

from voice.speech_to_text import SpeechToText
from voice.text_to_speech import TextToSpeech
from voice.voice_controller import VoiceController


def process_text_command(
    user_input,
    router,
    brain,
    speaker
):

    if user_input.lower().strip() == "exit":

        speaker.speak(
            "Shutting down. Goodbye."
        )

        return False

    tool_response = router.route(
        user_input
    )

    if tool_response:

        print(
            f"JARVIS: {tool_response}"
        )

        speaker.speak(
            tool_response
        )

        return True

    response = brain.think(
        user_input
    )

    print(
        f"JARVIS: {response}"
    )

    speaker.speak(
        response
    )

    return True


def main():

    # ==========================================
    # CORE
    # ==========================================

    jarvis = JarvisBrain()

    registry = ToolRegistry()

    router = IntentRouter(
        registry,
        jarvis
    )

    # ==========================================
    # VOICE
    # ==========================================

    stt = SpeechToText()

    speaker = TextToSpeech()

    voice = VoiceController(
        speech_to_text=stt,
        text_to_speech=speaker,
        router=router,
        brain=jarvis
    )

    # ==========================================
    # STARTUP
    # ==========================================

    print("=" * 50)
    print("              J.A.R.V.I.S")
    print("        Just A Rather Very")
    print("        Intelligent System")
    print("=" * 50)

    print(
        "JARVIS: Online."
    )

    print(
        "JARVIS: Voice interface ready."
    )

    print(
        "JARVIS: Say 'Jarvis' to activate."
    )

    print(
        "JARVIS: Keyboard remains available as backup."
    )

    print()

    # ==========================================
    # VOICE MODE
    # ==========================================

    voice.start()


if __name__ == "__main__":
    main()