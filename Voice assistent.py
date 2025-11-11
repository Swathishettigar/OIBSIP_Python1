"""
Advanced Voice Assistant with NLP
Implements all key concepts: Speech Recognition, NLP, Task Automation,
Error Handling, Privacy, and Customization
"""

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import smtplib
import requests
import json
import os
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import re
from difflib import SequenceMatcher

class VoiceAssistant:
    def __init__(self):
        # Initialize speech recognition and text-to-speech
        self.recognizer = sr.Recognizer()
        self.engine = pyttsx3.init()
        self.setup_voice()
        
        # Custom commands dictionary for personalization
        self.custom_commands = {}
        self.load_custom_commands()
        
        # User preferences (Privacy & Security)
        self.user_name = "User"
        self.email_config = {}
        
    def setup_voice(self):
        """Configure voice properties"""
        voices = self.engine.getProperty('voices')
        self.engine.setProperty('voice', voices[1].id)  # Female voice
        self.engine.setProperty('rate', 175)  # Speed
        self.engine.setProperty('volume', 0.9)
        
    def speak(self, text):
        """Text-to-speech output with error handling"""
        try:
            print(f"Assistant: {text}")
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")
    
    def listen(self):
        """
        Speech Recognition with error handling
        Challenge: Handle ambient noise and unclear speech
        """
        with sr.Microphone() as source:
            print("Listening...")
            try:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                
                print("Recognizing...")
                query = self.recognizer.recognize_google(audio, language='en-US')
                print(f"User said: {query}")
                return query.lower()
                
            except sr.WaitTimeoutError:
                self.speak("I didn't hear anything. Please try again.")
                return None
            except sr.UnknownValueError:
                self.speak("Sorry, I didn't understand that. Could you repeat?")
                return None
            except sr.RequestError as e:
                self.speak("Network error. Please check your connection.")
                print(f"Request error: {e}")
                return None
            except Exception as e:
                print(f"Error: {e}")
                return None
    
    def process_nlp(self, query):
        """
        Natural Language Processing
        Challenge: Understand user intent from natural speech
        """
        query = query.lower().strip()
        
        # Intent classification using keyword matching and fuzzy matching
        intents = {
            'greeting': ['hello', 'hi', 'hey', 'good morning', 'good evening'],
            'time': ['time', 'what time', 'current time'],
            'date': ['date', 'what date', 'today', 'day'],
            'weather': ['weather', 'temperature', 'forecast'],
            'email': ['send email', 'email', 'mail to'],
            'search': ['search', 'google', 'look up', 'find'],
            'reminder': ['remind me', 'reminder', 'set reminder'],
            'news': ['news', 'headlines', 'latest news'],
            'joke': ['joke', 'make me laugh', 'tell me a joke'],
            'exit': ['exit', 'quit', 'goodbye', 'bye', 'stop']
        }
        
        # Find best matching intent
        best_intent = None
        best_score = 0
        
        for intent, keywords in intents.items():
            for keyword in keywords:
                score = SequenceMatcher(None, query, keyword).ratio()
                if keyword in query:
                    score += 0.5  # Boost exact matches
                if score > best_score:
                    best_score = score
                    best_intent = intent
        
        return best_intent, query
    
    def get_time(self):
        """Get current time"""
        now = datetime.datetime.now()
        time_str = now.strftime("%I:%M %p")
        self.speak(f"The current time is {time_str}")
    
    def get_date(self):
        """Get current date"""
        now = datetime.datetime.now()
        date_str = now.strftime("%B %d, %Y")
        day = now.strftime("%A")
        self.speak(f"Today is {day}, {date_str}")
    
    def get_weather(self, city="Mysuru"):
        """
        Task Automation: Fetch weather data using API
        Challenge: Handle API errors and rate limits
        """
        try:
            # Using OpenWeatherMap API (replace with your API key)
            api_key = "YOUR_API_KEY_HERE"  # Get from openweathermap.org
            base_url = "http://api.openweathermap.org/data/2.5/weather"
            
            params = {
                'q': city,
                'appid': api_key,
                'units': 'metric'
            }
            
            response = requests.get(base_url, params=params, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                temp = data['main']['temp']
                desc = data['weather'][0]['description']
                self.speak(f"The temperature in {city} is {temp} degrees celsius with {desc}")
            elif response.status_code == 401:
                self.speak("Weather API key not configured. Please add your API key.")
            else:
                self.speak("Unable to fetch weather data at the moment.")
                
        except requests.exceptions.Timeout:
            self.speak("Weather service timed out. Please try again.")
        except requests.exceptions.RequestException as e:
            self.speak("Network error while fetching weather.")
            print(f"Weather error: {e}")
    
    def send_email(self, query):
        """
        Task Automation: Send emails
        Privacy & Security: Secure credential handling
        """
        try:
            self.speak("Who do you want to send the email to?")
            recipient = self.listen()
            
            if not recipient:
                return
            
            self.speak("What should be the subject?")
            subject = self.listen()
            
            if not subject:
                return
            
            self.speak("What should I say in the email?")
            message = self.listen()
            
            if not message:
                return
            
            # Security: Use environment variables or secure storage
            sender_email = os.getenv('EMAIL_ADDRESS', 'your_email@gmail.com')
            sender_password = os.getenv('EMAIL_PASSWORD', 'your_app_password')
            
            # Create email
            msg = MIMEMultipart()
            msg['From'] = sender_email
            msg['To'] = recipient
            msg['Subject'] = subject
            msg.attach(MIMEText(message, 'plain'))
            
            # Send email
            with smtplib.SMTP('smtp.gmail.com', 587) as server:
                server.starttls()
                server.login(sender_email, sender_password)
                server.send_message(msg)
            
            self.speak("Email sent successfully!")
            
        except smtplib.SMTPAuthenticationError:
            self.speak("Email authentication failed. Please check credentials.")
        except Exception as e:
            self.speak("Failed to send email. Please try again.")
            print(f"Email error: {e}")
    
    def web_search(self, query):
        """Search the web"""
        search_term = query.replace("search", "").replace("google", "").strip()
        if search_term:
            url = f"https://www.google.com/search?q={search_term}"
            webbrowser.open(url)
            self.speak(f"Searching for {search_term}")
        else:
            self.speak("What would you like to search for?")
    
    def set_reminder(self, query):
        """
        Task Automation: Set reminders
        Challenge: Parse natural language time expressions
        """
        self.speak("What should I remind you about?")
        reminder_text = self.listen()
        
        if reminder_text:
            self.speak("When should I remind you? Say the time.")
            time_input = self.listen()
            
            # Simple reminder storage (could integrate with calendar APIs)
            reminder = {
                'text': reminder_text,
                'time': time_input,
                'created': datetime.datetime.now().isoformat()
            }
            
            self.save_reminder(reminder)
            self.speak(f"Reminder set: {reminder_text} at {time_input}")
    
    def get_news(self):
        """
        Task Automation: Fetch news headlines
        Challenge: Parse and present data effectively
        """
        try:
            # Using NewsAPI (get free key from newsapi.org)
            api_key = "YOUR_NEWS_API_KEY"
            url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"
            
            response = requests.get(url, timeout=5)
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get('articles', [])[:5]
                
                self.speak("Here are the top headlines:")
                for i, article in enumerate(articles, 1):
                    title = article.get('title', 'No title')
                    self.speak(f"Headline {i}: {title}")
            else:
                self.speak("Unable to fetch news. API key may not be configured.")
                
        except Exception as e:
            self.speak("Error fetching news.")
            print(f"News error: {e}")
    
    def tell_joke(self):
        """Fun feature: Tell jokes"""
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why did the developer go broke? Because he used up all his cache!",
            "What's a programmer's favorite place? The Foo Bar!",
            "Why do Python programmers prefer snake case? Because they can't C#!"
        ]
        import random
        joke = random.choice(jokes)
        self.speak(joke)
    
    def add_custom_command(self):
        """
        Customization: Allow users to add custom commands
        Challenge: User-defined functionality without security risks
        """
        self.speak("What phrase should trigger the custom command?")
        trigger = self.listen()
        
        if not trigger:
            return
        
        self.speak("What should I say or do when you say that?")
        response = self.listen()
        
        if response:
            self.custom_commands[trigger] = response
            self.save_custom_commands()
            self.speak(f"Custom command added. When you say {trigger}, I'll respond with {response}")
    
    def load_custom_commands(self):
        """Load custom commands from file"""
        try:
            if os.path.exists('custom_commands.json'):
                with open('custom_commands.json', 'r') as f:
                    self.custom_commands = json.load(f)
        except Exception as e:
            print(f"Error loading custom commands: {e}")
    
    def save_custom_commands(self):
        """Save custom commands to file"""
        try:
            with open('custom_commands.json', 'w') as f:
                json.dump(self.custom_commands, f, indent=2)
        except Exception as e:
            print(f"Error saving custom commands: {e}")
    
    def save_reminder(self, reminder):
        """Save reminder to file"""
        try:
            reminders = []
            if os.path.exists('reminders.json'):
                with open('reminders.json', 'r') as f:
                    reminders = json.load(f)
            
            reminders.append(reminder)
            
            with open('reminders.json', 'w') as f:
                json.dump(reminders, f, indent=2)
        except Exception as e:
            print(f"Error saving reminder: {e}")
    
    def greet(self):
        """Personalized greeting"""
        hour = datetime.datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 18:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        
        self.speak(f"{greeting}! I'm your voice assistant. How can I help you today?")
    
    def run(self):
        """
        Main execution loop with comprehensive error handling
        """
        self.greet()
        
        while True:
            try:
                query = self.listen()
                
                if query is None:
                    continue
                
                # Check custom commands first
                if query in self.custom_commands:
                    self.speak(self.custom_commands[query])
                    continue
                
                # Process with NLP
                intent, processed_query = self.process_nlp(query)
                
                # Execute based on intent
                if intent == 'greeting':
                    self.speak("Hello! How can I assist you?")
                
                elif intent == 'time':
                    self.get_time()
                
                elif intent == 'date':
                    self.get_date()
                
                elif intent == 'weather':
                    # Extract city if mentioned
                    city = "Mysuru"  # Default
                    self.get_weather(city)
                
                elif intent == 'email':
                    self.send_email(query)
                
                elif intent == 'search':
                    self.web_search(query)
                
                elif intent == 'reminder':
                    self.set_reminder(query)
                
                elif intent == 'news':
                    self.get_news()
                
                elif intent == 'joke':
                    self.tell_joke()
                
                elif intent == 'exit':
                    self.speak("Goodbye! Have a great day!")
                    break
                
                elif 'add custom command' in query:
                    self.add_custom_command()
                
                else:
                    self.speak("I'm not sure how to help with that. Could you rephrase?")
                    
            except KeyboardInterrupt:
                self.speak("Shutting down. Goodbye!")
                break
            except Exception as e:
                print(f"Unexpected error: {e}")
                self.speak("Something went wrong. Let's try again.")


if __name__ == "__main__":
    print("=" * 60)
    print("ADVANCED VOICE ASSISTANT")
    print("=" * 60)
    print("\nFeatures:")
    print("- Speech Recognition with error handling")
    print("- Natural Language Processing")
    print("- Task Automation (Weather, News, Email)")
    print("- Custom Commands")
    print("- Privacy & Security considerations")
    print("\nRequired Libraries:")
    print("pip install SpeechRecognition pyttsx3 pyaudio requests")
    print("\nNote: Configure API keys for weather and news features")
    print("=" * 60)
    
    assistant = VoiceAssistant()
    assistant.run()