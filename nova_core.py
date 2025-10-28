import datetime
import wikipedia
import pyjokes
import pywhatkit
import webbrowser
import urllib.parse
import os
import platform

def process_command(command):
    command = command.lower().strip()

    if 'play' in command:
        song = command.replace('play', '').strip()
        query = urllib.parse.quote(song)

        # Spotify URI format   
        spotify_uri = f"spotify:search:{query}"

        try:
            if platform.system() == "Windows":
                os.startfile(spotify_uri)
            elif platform.system() == "Darwin":  # macOS
                os.system(f"open {spotify_uri}")
            elif platform.system() == "Linux":
                os.system(f"xdg-open {spotify_uri}")
            return f"Opening Spotify and searching for {song}"
        except Exception as e:
            return f"Couldn't open Spotify app: {e}"

    elif 'how are you' in command:
        return "Feeling electric, Pushkar! Ready to assist."

    elif 'your name' in command or 'who are you' in command:
        return "I'm Nova, your voice-powered AI sidekick. Let's make magic happen."

    elif 'time' in command:
        return datetime.datetime.now().strftime("Current time is %I:%M %p")

    elif 'date' in command:
        return datetime.date.today().strftime("Today's date is %B %d, %Y")

    elif 'joke' in command:
        return pyjokes.get_joke()

    elif 'weather' in command:
        pywhatkit.search("current weather in Pune")
        return "Searching current weather in Pune"

    elif 'news' in command:
        pywhatkit.search("latest news India")
        return "Fetching the latest headlines"

    elif 'open youtube' in command:
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube"

    elif 'open google' in command:
        webbrowser.open("https://www.google.com")
        return "Opening Google"

    elif 'location' in command:
        webbrowser.open("https://www.google.com/maps")
        return "Opening your current location"

    elif 'who is' in command or 'what is' in command or 'tell me about' in command:
        topic = command.replace('who is', '').replace('what is', '').replace('tell me about', '').strip()
        try:
            return wikipedia.summary(topic, sentences=2)
        except:
            return "Sorry, I couldn't find information on that topic."

    else:
        try:
            return wikipedia.summary(command, sentences=2)
        except:
            return "I couldn't find an answer. Try asking differently."