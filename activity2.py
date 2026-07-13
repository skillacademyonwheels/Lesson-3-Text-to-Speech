import sounddevice as sd
import numpy as np
import speech_recognition as sr
import pyttsx3
from googletrans import Translator

SAMPLE_RATE = 16000   # Hz, good for speech recognition
CHANNELS = 1
SAMPLE_WIDTH = 2       # bytes per sample (int16 = 2 bytes)


def speack(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed percent (can go over 100)
    voices = engine.getProperty('voices')

    # Set voice based on language
    if language == "en":
        engine.setProperty('voice', voices[0].id)
    else:
        engine.setProperty('voice', voices[1].id)

    engine.say(text)
    engine.runAndWait()


def record_audio(duration=5, samplerate=SAMPLE_RATE):
    """Capture audio from the default microphone using sounddevice."""
    print("Listening...")
    recording = sd.rec(
        int(duration * samplerate),
        samplerate=samplerate,
        channels=CHANNELS,
        dtype='int16'
    )
    sd.wait()  # Block until recording is finished
    print("Recording complete")
    return recording


def speech_to_text(language="en-US", duration=5):
    """Record audio via sounddevice and run it through Google's speech recognizer."""
    recognizer = sr.Recognizer()

    audio_np = record_audio(duration=duration)
    audio_bytes = audio_np.tobytes()

    # Wrap the raw PCM bytes in an AudioData object that speech_recognition understands
    audio_data = sr.AudioData(audio_bytes, SAMPLE_RATE, SAMPLE_WIDTH)

    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio_data, language=language)
        print(f"User said: {text}")
        return text
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return None
    except sr.RequestError:
        print("Could not request results; check your network connection.")
        return None


def translate_text(text, dest_language):
    translator = Translator()
    translated = translator.translate(text, dest=dest_language)
    print(f"Translated text: {translated.text}")
    return translated.text


def display_language_options():
    languages = {
        "1": ("English", "en", "en-US"),
        "2": ("Spanish", "es", "es-ES"),
        "3": ("French", "fr", "fr-FR"),
        "4": ("German", "de", "de-DE"),
        "5": ("Chinese", "zh-cn", "zh-CN")
    }

    print("Select a language:")
    for key, (name, _, _) in languages.items():
        print(f"{key}. {name}")

    choice = input("Enter the number corresponding to your choice: ")
    return languages.get(choice, languages["1"])


def main():
    lang_name, lang_code, speech_code = display_language_options()

    speack(f"Please speak now in {lang_name}", language=lang_code)
    user_text = speech_to_text(language=speech_code, duration=5)

    if user_text:
        translated_text = translate_text(user_text, dest_language=lang_code)
        speack(translated_text, language=lang_code)


if __name__ == "__main__":
    main()