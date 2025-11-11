# Advanced Voice Assistant with NLP

A Python-based voice assistant implementing speech recognition, natural language processing, and task automation capabilities.

## Features

- Speech Recognition with ambient noise handling
- Text-to-Speech output
- Natural Language Processing for intent classification
- Task Automation (Weather, News, Email, Web Search, Reminders)
- Custom voice commands
- Error handling for network and API failures
- Secure credential management

## Prerequisites

- Python 3.7+
- Microphone
- Internet connection

## Installation

Install required libraries:

```bash
pip install SpeechRecognition pyttsx3 pyaudio requests
```

## Configuration

### API Keys

Replace placeholder API keys in the code:

**Weather (line 152):**
- Sign up at [openweathermap.org](https://openweathermap.org/api)
- Replace `YOUR_API_KEY_HERE` with your API key

**News (line 245):**
- Sign up at [newsapi.org](https://newsapi.org/)
- Replace `YOUR_NEWS_API_KEY` with your API key

### Email Configuration

Set environment variables for email functionality:

```bash
# Windows
set EMAIL_ADDRESS=your_email@gmail.com
set EMAIL_PASSWORD=your_app_password

# Linux/Mac
export EMAIL_ADDRESS="your_email@gmail.com"
export EMAIL_PASSWORD="your_app_password"
```

## Usage

Run the program:

```bash
python "Voice assistent.py"
```

### Available Commands

- **Greeting**: "hello", "hi", "hey"
- **Time**: "what time", "current time"
- **Date**: "what date", "today"
- **Weather**: "weather", "temperature"
- **Search**: "search", "google", "look up"
- **Email**: "send email", "mail to"
- **News**: "news", "headlines"
- **Reminder**: "remind me", "set reminder"
- **Joke**: "tell me a joke"
- **Custom Command**: "add custom command"
- **Exit**: "exit", "quit", "goodbye"

## Implementation Details

### Speech Recognition
- Uses Google Speech Recognition API
- Adjusts for ambient noise
- Timeout handling (5 seconds)
- Phrase time limit (10 seconds)

### Natural Language Processing
- Intent classification using keyword matching
- Fuzzy string matching with SequenceMatcher
- Query preprocessing and normalization

### Task Automation
- **Weather**: OpenWeatherMap API integration
- **News**: NewsAPI integration (top 5 headlines for India)
- **Email**: SMTP with Gmail support
- **Web Search**: Opens Google search in default browser
- **Reminders**: Saved to `reminders.json`

### Error Handling
- WaitTimeoutError: No audio detected
- UnknownValueError: Speech not understood
- RequestError: Network/API errors
- SMTPAuthenticationError: Email authentication failures

### Data Storage
- Custom commands: `custom_commands.json`
- Reminders: `reminders.json`

## Technical Stack

- **speech_recognition**: Speech-to-text conversion
- **pyttsx3**: Text-to-speech engine
- **requests**: HTTP requests for APIs
- **smtplib**: Email sending
- **difflib**: Fuzzy string matching

## Project Structure

```
Voice assistent.py          # Main application
custom_commands.json        # Stores custom commands (auto-generated)
reminders.json             # Stores reminders (auto-generated)
```

## Error Messages

The assistant provides specific feedback for:
- No audio input
- Unrecognized speech
- Network connectivity issues
- API authentication failures
- Missing API keys

## Security Considerations

- Credentials stored in environment variables
- No hardcoded passwords
- Secure SMTP connection with TLS

## Limitations

- Default city for weather: Mysuru
- News limited to India (country=in)
- Reminders stored but not triggered automatically
- English language only (en-US)
