# config.py
"""
Configuration file for Claude Screen Monitor
"""

class Config:
    # API Settings
    CLAUDE_MODEL = "claude-sonnet-4-5-20250929"
    MAX_TOKENS = 200
    
    # Capture Settings
    FPS = 3
    CAPTURE_RESOLUTION = (1280, 720)  # Resize to this
    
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
    
    # Cost Estimates (per million tokens)
    CLAUDE_INPUT_COST = 3.00
    CLAUDE_OUTPUT_COST = 15.00
    TOKENS_PER_IMAGE = 800
    TOKENS_PER_RESPONSE = 100
    
    # Storage
    SAVE_CONVERSATION_HISTORY = True
    HISTORY_FILE = "conversation_history.json"
    FRAME_HISTORY_SIZE = 10