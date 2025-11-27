import speech_recognition as sr
import pyttsx3
from googletrans import Translator

### Initialize  the recognizer and text-to-speech engine
def speack(text,language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)  # Speed percent (can go over 100)
    voices = engine.getProperty('voices')
    
    # Set voice based on language
    if language == "en":
        engine.setProperty('voice',voices[0].id) 
    else:
        engine.setProperty('voice',voices[1].id)
    
    engine.say(text)
    engine.runAndWait()

def speech_to_text(language="en-US"):   
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    
    with microphone as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    
    try:
        print("Recognizing...")
        text = recognizer.recognize_google(audio, language=language)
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
    for key,(name, _, _) in languages.items():
        print(f"{key}. {name}")
    
    choice = input("Enter the number corresponding to your choice: ")
    return languages.get(choice, languages["1"])

def main():
    lang_name, lang_code, speech_code = display_language_options()
    
    speack(f"Please speak now in {lang_name}", language=lang_code)
    user_text = speech_to_text(language=speech_code)
    
    if user_text:
        translated_text = translate_text(user_text, dest_language=lang_code)
        speack(translated_text, language=lang_code)
    
if __name__ == "__main__":
    main()
    