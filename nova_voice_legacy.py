import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pyjokes
import pywhatkit
from colorama import init, Fore, Style
import time

# Initialize colorama for styled console output
init(autoreset=True)

# Initialize recognizer and text-to-speech engine
listener = sr.Recognizer()
engine = pyttsx3.init('sapi5')

# Set voice (female preferred, fallback to male)
voices = engine.getProperty('voices')
try:
    engine.setProperty('voice', voices[1].id)
except:
    engine.setProperty('voice', voices[0].id)

# Stylized print
def print_status(message, color=Fore.CYAN):
    print(color + Style.BRIGHT + message)

# Speak out loud
def talk(text):
    print_status(f"🔊 Speaking: {text}", Fore.GREEN)
    try:
        engine.say(text)
        engine.runAndWait()
        time.sleep(0)  # brief pause to avoid overlapping speech
    except Exception as e:
        print_status(f"🧨 pyttsx3 error: {e}", Fore.RED)

# Greet user based on time
def greet_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        talk("Good morning, Pushkar!")
    elif hour < 18:
        talk("Good afternoon!")
    else:
        talk("Good evening!")
    talk("I’m Nova, your personal assistant. Ready to help you anytime.")

# Listen for command
def take_command():
    try:
        with sr.Microphone() as source:
            print_status("🎤 Listening...", Fore.YELLOW)
            listener.adjust_for_ambient_noise(source)
            voice = listener.listen(source, timeout=5, phrase_time_limit=5)
            print_status("🔍 Recognizing...", Fore.MAGENTA)
            command = listener.recognize_google(voice)
            command = command.lower()
            print_status(f"🗣️ You said: {command}", Fore.BLUE)
            with open("command_log.txt", "a") as log:
                log.write(command + "\n")
            return command
    except Exception as e:
        print_status(f"⚠️ Error: {e}", Fore.RED)
        talk("Sorry, I didn't catch that.")
    return ""

# Run assistant
def run_assistant():
    command = take_command()

    if 'pushkar' in command:
        command = command.replace('pushkar', '').strip()

        if 'exit' in command or 'stop' in command or 'quit' in command:
            talk("Goodbye! Have a great day.")
            print_status("👋 Exiting assistant...", Fore.RED)
            exit()

        elif 'play' in command:
            song = command.replace('play', '').strip()
            if song:
                talk('Playing ' + song)
                pywhatkit.playonyt(song)
            else:
                talk("Please tell me what you'd like to play.")

        elif 'time' in command:
            time_now = datetime.datetime.now().strftime('%I:%M %p')
            talk('Current time is ' + time_now)

        elif 'date' in command:
            date_today = datetime.date.today().strftime('%B %d, %Y')
            talk("Today's date is " + date_today)

        elif 'who is' in command or 'what is' in command or 'tell me about' in command:
            topic = command.replace('who is', '').replace('what is', '').replace('tell me about', '').strip()
            try:
                info = wikipedia.summary(topic, sentences=2)
                print_status(info, Fore.LIGHTBLUE_EX)
                talk(info)
            except:
                talk("Sorry, I couldn't find information on that topic.")

        elif 'joke' in command:
            joke = pyjokes.get_joke()
            talk(joke)

        elif 'open youtube' in command:
            webbrowser.open('https://www.youtube.com')
            talk("Opening YouTube")

        elif 'open google' in command:
            webbrowser.open('https://www.google.com')
            talk("Opening Google")

        elif 'weather' in command:
            talk("Let me search that for you.")
            pywhatkit.search("current weather in Pune")

        elif 'location' in command:
            talk("Opening your current location.")
            webbrowser.open("https://www.google.com/maps")

        elif 'news' in command:
            talk("Fetching the latest headlines for you.")
            pywhatkit.search("latest news India")

        elif 'history' in command:
            try:
                with open("command_log.txt", "r") as log:
                    history = log.readlines()[-5:]
                    talk("Here's your recent command history:")
                    for line in history:
                        print_status("🕘 " + line.strip(), Fore.GREEN)
            except:
                talk("No history found.")

        else:
            try:
                info = wikipedia.summary(command, sentences=2)
                print_status(info, Fore.LIGHTBLUE_EX)
                talk(info)
            except:
                talk("I couldn't find an answer. Try asking differently.")
    else:
        print_status("🕶️ Wake word not detected. Say 'Pushkar' to activate.", Fore.LIGHTBLACK_EX)

# Start assistant
greet_user()
while True:
    run_assistant()