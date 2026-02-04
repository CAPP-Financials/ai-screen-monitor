# config_gemini.py
"""
Configuration file for Gemini Screen Monitor with Voice Activation
"""

class Config:
    # API Settings
    GEMINI_MODEL = "gemini-2.0-flash-exp"
    MAX_TOKENS = 200
    
    # Capture Settings
    FPS = 3
    CAPTURE_RESOLUTION = (1280, 720)  # Resize to this
    
    # Voice Activation Settings
    ENABLE_VOICE_ACTIVATION = True
    ACTIVATION_PHRASE = "let's go live with screen"
    DEACTIVATION_PHRASE = "stop screen monitoring"
    
    # Filtering Settings
    ENABLE_FILTERING = True
    SIMILARITY_THRESHOLD = 0.95  # 95% similar = filter out
    IDLE_THRESHOLD_SECONDS = 30
    ACTIVITY_WINDOW_SECONDS = 10
    MIN_SEND_INTERVAL_SECONDS = 60  # Min time between sends
    
    # Activity Scoring
    MAX_MOUSE_EVENTS_PER_WINDOW = 50
    MAX_KEY_EVENTS_PER_WINDOW = 100
    MOUSE_WEIGHT = 0.3
    KEYBOARD_WEIGHT = 0.7
    
    # OCR Settings
    OCR_ENABLED = True
    TEXT_SIMILARITY_THRESHOLD = 0.7
    
    # Cost Estimates (per million tokens) - Gemini 2.0 Flash
    GEMINI_INPUT_COST = 0.075   # $0.075 per million input tokens
    GEMINI_OUTPUT_COST = 0.30    # $0.30 per million output tokens
    TOKENS_PER_IMAGE = 800
    TOKENS_PER_RESPONSE = 100
    
    # Storage
    SAVE_CONVERSATION_HISTORY = True
    HISTORY_FILE = "gemini_conversation_history.json"
    FRAME_HISTORY_SIZE = 10
