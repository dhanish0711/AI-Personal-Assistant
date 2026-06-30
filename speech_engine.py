import speech_recognition as sr
import pyttsx3
import sys

# Initialize TTS Engine safely
tts_engine = None
try:
    tts_engine = pyttsx3.init()
    # Adjust speech rate (default is usually around 200, 160-180 is more natural)
    tts_engine.setProperty('rate', 175)
    # Set volume (0.0 to 1.0)
    tts_engine.setProperty('volume', 1.0)
    
    # Optional: Try setting a female voice if available
    voices = tts_engine.getProperty('voices')
    for voice in voices:
        if "female" in voice.name.lower() or "zira" in voice.name.lower():
            tts_engine.setProperty('voice', voice.id)
            break
except Exception as e:
    print(f"[Warning] Text-to-speech initialization failed: {e}", file=sys.stderr)

def speak(text, verbose=True):
    """Speaks the provided text and prints it to the console."""
    if verbose:
        print(f"Nova: {text}")
        
    if tts_engine:
        try:
            # Under FastAPI/web environment, pyttsx3 runAndWait can block or cause issues.
            # We wrap it to handle runAndWait safely.
            tts_engine.say(text)
            tts_engine.runAndWait()
        except Exception as e:
            # Fallback if speaking fails
            print(f"[Warning] Could not play audio: {e}", file=sys.stderr)
    else:
        # TTS not initialized
        pass

def listen(timeout=5, phrase_time_limit=8):
    """
    Listens to the microphone and converts speech to text.
    Returns the recognized string, or None if failed.
    """
    recognizer = sr.Recognizer()
    
    # Adjust sensitivity thresholds
    recognizer.dynamic_energy_threshold = True
    
    try:
        with sr.Microphone() as source:
            print("\nListening... (Speak now)")
            # Adjust for ambient noise
            recognizer.adjust_for_ambient_noise(source, duration=1)
            
            try:
                audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
                print("Processing speech...")
            except sr.WaitTimeoutError:
                print("Listening timed out. No speech detected.")
                return None
                
        try:
            # Use Google Web Speech API (free, no key required for basic usage)
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand the audio.")
            speak("Sorry, I didn't quite catch that. Could you please repeat?")
            return None
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            speak("I'm having trouble connecting to my speech recognition service.")
            return None
            
    except OSError as e:
        print(f"\n[Error] Microphone not found or PyAudio not installed: {e}", file=sys.stderr)
        print("Please ensure a microphone is connected, or type your command instead.")
        return None
    except Exception as e:
        print(f"\n[Error] Speech recognition failed: {e}", file=sys.stderr)
        return None
