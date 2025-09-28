# Configuration file for College Chatbot

# Flask Configuration
DEBUG = True
HOST = '0.0.0.0'
PORT = 5000

# College Information - Customize these for your specific college
COLLEGE_CONFIG = {
    "name": "Your College Name",
    "short_name": "YCN",
    "established": "1950",
    "location": "Your City, State",
    "website": "www.yourcollege.edu",
    "phone": "+1-234-567-8900",
    "email": "info@yourcollege.edu",
    "motto": "Excellence in Education",
    "type": "Public/Private University"
}

# Chatbot Behavior Settings
CHATBOT_CONFIG = {
    "response_delay": 0.5,  # Seconds to simulate typing
    "max_message_length": 1000,
    "enable_easter_eggs": True,
    "default_language": "en",
    "greeting_messages": [
        "Hello! Welcome to our college chatbot.",
        "Hi there! I'm here to help you with college information.",
        "Greetings! How can I assist you today?"
    ]
}

# Features to enable/disable
FEATURES = {
    "course_info": True,
    "admission_info": True,
    "faculty_info": True,
    "facilities_info": True,
    "calendar_info": True,
    "student_services": True,
    "contact_info": True
}

# API Keys (if needed for external services)
API_KEYS = {
    "openai_api_key": "",  # Add your OpenAI API key here if you want to use GPT
    "google_maps_key": "",  # For location services
}
