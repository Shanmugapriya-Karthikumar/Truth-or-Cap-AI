"""
Configuration file for Truth or Cap AI
Customize app behavior here without modifying app.py
"""

# ============================================================================
# EXAGGERATION KEYWORDS
# ============================================================================
# Add or remove keywords to detect exaggeration
EXAGGERATION_KEYWORDS = [
    "always", "never", "literally", "everyone", "no one",
    "whole day", "entire life", "best ever", "worst ever",
    "absolutely", "completely", "totally", "definitely",
    "nobody", "everybody", "all the time", "forever",
    "anything", "everything", "nothing", "always",
    "constantly", "extremely", "incredibly", "amazingly"
]

# ============================================================================
# EMOTION LABELS
# ============================================================================
# Emotions to detect (if using transformer-based detection)
EMOTIONS = ["happy", "sad", "angry", "nervous", "neutral"]

# ============================================================================
# SCORING WEIGHTS
# ============================================================================
# Adjust how much each factor contributes to final truth score
SENTIMENT_WEIGHT = 0.4        # Sentiment analysis contribution
EXAGGERATION_WEIGHT = 0.4     # Exaggeration detection contribution
EMOTION_WEIGHT = 0.2          # Emotion confidence contribution

# ============================================================================
# CLASSIFICATION THRESHOLDS
# ============================================================================
# Adjust these to make the app more/less strict
TRUTH_THRESHOLD = 70          # Score >= this = "Likely True"
EXAGGERATION_THRESHOLD = 40   # Score < this = "Uncertain"
# Scores between EXAGGERATION_THRESHOLD and TRUTH_THRESHOLD = "Exaggeration"

# ============================================================================
# APP APPEARANCE
# ============================================================================
APP_TITLE = "Truth or Cap AI 🤖"
APP_SUBTITLE = "Detect Lies, Exaggerations & Uncertain Statements"
APP_ICON = "🤖"

# Color codes for results
COLORS = {
    "likely_true": "#90EE90",      # Green
    "exaggeration": "#FFFFE0",     # Yellow
    "uncertain": "#FFB6C1"         # Pink
}

# ============================================================================
# EXPLANATIONS
# ============================================================================
# Customize funny explanations here
FUN_MODE_EXPLANATIONS = {
    "likely_true": [
        "🎯 Your statement is looking pretty truthful! {emotion} vibes are giving honest energy.",
        "✨ This sounds legit! No cap detected here. Your {emotion} delivery sells it.",
        "🎪 Truth alarm isn't going off! You seem genuinely {emotion}."
    ],
    "exaggeration": [
        "🚨 Hold up! I caught some cap-like energy. Words like '{keywords}' got my BS detector tingling.",
        "📢 Sounds a bit spicy! Words like '{keywords}' suggest you might be adding a little extra sauce.",
        "🤥 My lie detector is vibrating! '{keywords}' are classic exaggeration tells."
    ],
    "uncertain": [
        "🤷 Honestly? I'm not sure what you're cooking here. Could go either way with {emotion} vibes.",
        "❓ This one's a puzzle! The {emotion} energy is mixed. Could be true, could be cap.",
        "🎲 I'm drawing a blank! Your statement is ambiguous. Need more evidence!"
    ]
}

# ============================================================================
# APP SETTINGS
# ============================================================================
DEFAULT_FUN_MODE = True        # Start with Fun Mode enabled
SHOW_DETAILED_BREAKDOWN = True # Show expandable detailed analysis
MAX_HISTORY_ITEMS = 10         # Maximum history items to display
AUTO_DOWNLOAD_NLTK = True      # Automatically download NLTK data

# ============================================================================
# ADVANCED SETTINGS
# ============================================================================
USE_TRANSFORMERS = True        # Try to use Hugging Face transformers
TRANSFORMER_MODEL = "facebook/bart-large-mnli"  # Model for zero-shot classification
SENTIMENT_NEUTRAL_RANGE = 0.3  # Range for neutral sentiment (-0.3 to 0.3)

# ============================================================================
# TEXT PREPROCESSING
# ============================================================================
CONVERT_TO_LOWERCASE = True    # Convert input to lowercase for analysis
REMOVE_SPECIAL_CHARS = False   # Remove special characters (not currently used)
MIN_TEXT_LENGTH = 1            # Minimum characters required to analyze

# ============================================================================
# EMOJI MAPPING
# ============================================================================
EMOJIS = {
    "likely_true": "✅",
    "exaggeration": "🤔",
    "uncertain": "❌"
}

# ============================================================================
# DEBUG SETTINGS
# ============================================================================
DEBUG_MODE = False             # Show debug information
SHOW_RAW_SCORES = False        # Show individual component scores
