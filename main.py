import speech_recognition as sr
import customtkinter as ctk
import pyttsx3
import webbrowser
import psutil
import wikipedia
import os
from datetime import datetime
import google.generativeai as genai
import pyttsx3

engine = pyttsx3.init()

engine.say("Hi Venkat, I am Jarvis")
engine.runAndWait()

model = genai.GenerativeModel("gemini-2.5-flash")


engine = pyttsx3.init()
engine.setProperty("rate", 170)


def ask_ai(question):
    try:
        response = model.generate_content(question)

        answer = response.text

        print("Jarvis:", answer)

        status.configure(text=answer[:80])

        engine.say(answer)
        engine.runAndWait()

    except Exception as e:
        print("AI Error:", e)

        status.configure(text="AI Error")

        engine.say("Sorry Venkat. AI is not available.")
        engine.runAndWait()


def search_wiki(query):
    try:
        result = wikipedia.summary(query, sentences=2)

        print(result)

        status.configure(text=result[:80])

        engine.say(result)
        engine.runAndWait()

    except Exception as e:
        print("Wikipedia Error:", e)

        engine.say("Sorry. Information not found.")
        engine.runAndWait()


def open_notepad():
    os.system("notepad")

def open_calculator():
    os.system("calc")


def open_google():
    status.configure(text="Opening Google...")
    webbrowser.open("https://www.google.com")

def open_youtube():
    status.configure(text="Opening YouTube...")
    webbrowser.open("https://www.youtube.com")


def speak_time():
    current_time = datetime.now().strftime("%I:%M %p")

    text = f"The current time is {current_time}"

    engine.say(text)
    engine.runAndWait()

def battery_alert():

    battery = psutil.sensors_battery()

    if battery:

        if battery.percent < 20:

            engine.say("Warning. Battery below twenty percent")
            engine.runAndWait()

    app.after(60000, battery_alert)


def update_battery():

    battery = psutil.sensors_battery()

    if battery:

        battery_label.configure(
            text=f"Battery : {battery.percent}%"
        )

    app.after(5000, update_battery)


def update_clock():

    current_time = datetime.now().strftime("%I:%M:%S %p")

    clock_label.configure(
        text=f"Time : {current_time}"
    )

    app.after(1000, update_clock)


def listen_command():

    recognizer = sr.Recognizer()

    try:

        with sr.Microphone() as source:

            status.configure(text="Listening...")

            recognizer.adjust_for_ambient_noise(source)

            audio = recognizer.listen(source)

        command = recognizer.recognize_google(audio)

        command = command.lower()

        print("You said:", command)

        if "google" in command:

            open_google()

        elif "youtube" in command:

            open_youtube()

        elif "time" in command:

            speak_time()

        elif "notepad" in command:

            open_notepad()

        elif "calculator" in command:

            open_calculator()

        elif "who is" in command:

            person = command.replace("who is", "").strip()

            search_wiki(person)

        elif "battery" in command:

            battery = psutil.sensors_battery()

            if battery:

                msg = f"Battery is {battery.percent} percent"

                engine.say(msg)
                engine.runAndWait()

        else:

            ask_ai(command)

        status.configure(text=f"You Said : {command}")

    except Exception as e:

        print("Error:", e)

        status.configure(text="Command not recognized")


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()

app.title("J.A.R.V.I.S")

app.geometry("1000x600")

title = ctk.CTkLabel(
    app,
    text="J.A.R.V.I.S",
    font=("Arial", 50, "bold")
)

title.pack(pady=30)

status = ctk.CTkLabel(
    app,
    text="Status : Online",
    font=("Arial", 20)
)

status.pack(pady=10)

battery_label = ctk.CTkLabel(
    app,
    text="Battery : Loading...",
    font=("Arial", 18)
)

battery_label.pack(pady=5)

clock_label = ctk.CTkLabel(
    app,
    text="Time : Loading...",
    font=("Arial", 18)
)

clock_label.pack(pady=5)

voice_btn = ctk.CTkButton(
    app,
    text="🎙 Voice Command",
    command=listen_command
)

voice_btn.pack(pady=10)

speak_btn = ctk.CTkButton(
    app,
    text="🕒 Tell Time",
    command=speak_time
)

speak_btn.pack(pady=10)

google_btn = ctk.CTkButton(
    app,
    text="🌐 Open Google",
    command=open_google
)

google_btn.pack(pady=10)

youtube_btn = ctk.CTkButton(
    app,
    text="▶ Open YouTube",
    command=open_youtube
)

youtube_btn.pack(pady=10)

update_battery()
update_clock()
battery_alert()

app.mainloop()