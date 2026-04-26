"""
Truth or Cap AI - A fun AI-powered lie detector chat application
Analyzes user text to determine if it's true, exaggerated, or uncertain
"""

import streamlit as st
from textblob import TextBlob
import nltk
from nltk.tokenize import word_tokenize
import numpy as np
import re
from datetime import datetime

# Global flag for transformers availability
HAS_TRANSFORMERS = False
emotion_model = None

@st.cache_resource
def load_nltk_data():
    """Load NLTK data with caching"""
    # Try newer punkt_tab first, fall back to punkt
    try:
        nltk.data.find('tokenizers/punkt_tab')
    except LookupError:
        try:
            nltk.download('punkt_tab', quiet=True)
        except:
            try:
                nltk.data.find('tokenizers/punkt')
            except LookupError:
                nltk.download('punkt', quiet=True)
    
    try:
        nltk.data.find('corpora/stopwords')
    except LookupError:
        nltk.download('stopwords', quiet=True)

@st.cache_resource
def load_emotion_model():
    """Load Hugging Face emotion model with caching"""
    global HAS_TRANSFORMERS, emotion_model
    try:
        from transformers import pipeline
        emotion_model = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")
        HAS_TRANSFORMERS = True
        return emotion_model
    except Exception as e:
        HAS_TRANSFORMERS = False
        return None

# Pre-load NLTK data on app start  
try:
    load_nltk_data()
except Exception as e:
    print(f"NLTK data loading issue: {e}")


# ============================================================================
# CORE ANALYSIS FUNCTIONS
# ============================================================================

def preprocess_text(text):
    """
    Preprocess text by converting to lowercase and removing special characters
    
    Args:
        text (str): Raw user input text
    
    Returns:
        tuple: (cleaned_text, tokens)
    """
    # Convert to lowercase
    cleaned = text.lower()
    
    # Tokenize
    tokens = word_tokenize(cleaned)
    
    return cleaned, tokens


def detect_exaggeration(text):
    """
    Detect exaggeration keywords and calculate exaggeration score
    
    Args:
        text (str): Preprocessed text (lowercase)
    
    Returns:
        tuple: (exaggeration_score, exaggeration_keywords_found)
    """
    # Keywords that typically indicate exaggeration
    exaggeration_keywords = [
        "always", "never", "literally", "everyone", "no one",
        "whole day", "entire life", "best ever", "worst ever",
        "absolutely", "completely", "totally", "definitely",
        "nobody", "everybody", "all the time", "forever"
    ]
    
    keywords_found = []
    count = 0
    
    # Search for exaggeration keywords
    for keyword in exaggeration_keywords:
        if keyword in text:
            keywords_found.append(keyword)
            count += 1
    
    # Calculate score: each keyword found increases score
    # Max out at 80 to leave room for sentiment analysis
    exaggeration_score = min(count * 20, 80)
    
    return exaggeration_score, keywords_found


def detect_emotion_transformers(text):
    """
    Detect emotion using Hugging Face transformers (if available)
    
    Args:
        text (str): User input text
    
    Returns:
        tuple: (detected_emotion, confidence)
    """
    model = load_emotion_model()
    if not model:
        return None, None
    
    try:
        candidate_labels = ["happy", "sad", "angry", "nervous", "neutral"]
        result = model(text, candidate_labels, multi_class=True)
        
        detected_emotion = result['labels'][0]
        confidence = round(result['scores'][0] * 100, 1)
        
        return detected_emotion, confidence
    except:
        return None, None


def detect_emotion(text):
    """
    Detect emotion using TextBlob polarity and subjectivity
    Falls back to transformer-based detection if available
    
    Args:
        text (str): User input text
    
    Returns:
        tuple: (emotion, confidence)
    """
    # Try transformer-based emotion detection first
    model = load_emotion_model()
    if model:
        emotion, confidence = detect_emotion_transformers(text)
        if emotion:
            return emotion, confidence
    
    # Fallback: Use TextBlob polarity and subjectivity
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity  # -1 (negative) to 1 (positive)
    subjectivity = blob.sentiment.subjectivity  # 0 (objective) to 1 (subjective)
    
    # Determine emotion based on polarity and subjectivity
    if polarity > 0.5:
        emotion = "happy"
        confidence = round((polarity * 100), 1)
    elif polarity < -0.5:
        if subjectivity > 0.6:
            emotion = "angry"
        else:
            emotion = "sad"
        confidence = round((abs(polarity) * 100), 1)
    elif polarity < -0.1:
        emotion = "nervous"
        confidence = round((abs(polarity) * 50), 1)
    else:
        emotion = "neutral"
        confidence = round(((1 - subjectivity) * 100), 1)
    
    return emotion, confidence


def calculate_truth_score(text):
    """
    Calculate a comprehensive truth score using multiple NLP techniques
    
    Args:
        text (str): User input text
    
    Returns:
        dict: Containing truth_score, exaggeration_score, sentiment_score, 
              emotion, confidence, and classification
    """
    # Preprocess
    cleaned_text, tokens = preprocess_text(text)
    
    # Sentiment analysis
    blob = TextBlob(cleaned_text)
    polarity = blob.sentiment.polarity
    
    # Convert sentiment to score (0-100)
    # Neutral/objective sentiment = higher truth score
    if abs(polarity) < 0.3:
        sentiment_score = 70  # Neutral is likely truthful
    elif polarity > 0:
        sentiment_score = 50  # Positive could be exaggeration
    else:
        sentiment_score = 40  # Negative might be uncertain
    
    # Detect exaggeration
    exaggeration_score, keywords = detect_exaggeration(cleaned_text)
    
    # Detect emotion
    emotion, emotion_confidence = detect_emotion(text)
    
    # Calculate final truth score
    # Sentiment: 40% weight, Exaggeration: 40% weight, Emotion: 20% weight
    final_truth_score = (
        sentiment_score * 0.4 +
        (100 - exaggeration_score) * 0.4 +
        (emotion_confidence if emotion_confidence else 50) * 0.2
    )
    
    # Round to nearest 5
    final_truth_score = round(final_truth_score / 5) * 5
    
    # Classify
    if final_truth_score >= 70:
        classification = "Likely True"
        emoji = "✅"
    elif final_truth_score >= 40:
        classification = "Exaggeration"
        emoji = "🤔"
    else:
        classification = "Uncertain"
        emoji = "❌"
    
    return {
        "truth_score": final_truth_score,
        "sentiment_score": sentiment_score,
        "exaggeration_score": exaggeration_score,
        "emotion": emotion,
        "confidence": emotion_confidence,
        "classification": classification,
        "emoji": emoji,
        "exaggeration_keywords": keywords,
        "polarity": polarity
    }


def generate_explanation(analysis_result, is_fun_mode=False):
    """
    Generate a user-friendly explanation of the analysis
    
    Args:
        analysis_result (dict): Result from calculate_truth_score()
        is_fun_mode (bool): If True, generate witty explanations
    
    Returns:
        str: Explanation text
    """
    classification = analysis_result["classification"]
    emotion = analysis_result["emotion"]
    exaggeration_keywords = analysis_result["exaggeration_keywords"]
    polarity = analysis_result["polarity"]
    
    if is_fun_mode:
        # Fun mode: witty, humorous explanations
        if classification == "Likely True":
            explanations = [
                f"🎯 Your statement is looking pretty truthful! Your {emotion} vibes are giving honest energy.",
                f"✨ This sounds legit! No cap detected here. Your {emotion} delivery sells it.",
                f"🎪 Truth alarm isn't going off! You seem genuinely {emotion}."
            ]
        elif classification == "Exaggeration":
            keywords_str = ", ".join(exaggeration_keywords[:2]) if exaggeration_keywords else "exaggeration keywords"
            explanations = [
                f"🚨 Hold up! I caught some cap-like energy. Words like '{keywords_str}' got my BS detector tingling.",
                f"📢 Sounds a bit spicy! Words like '{keywords_str}' suggest you might be adding a little extra sauce.",
                f"🤥 My lie detector is vibrating! '{keywords_str}' are classic exaggeration tells."
            ]
        else:  # Uncertain
            explanations = [
                f"🤷 Honestly? I'm not sure what you're cooking here. Could go either way with those {emotion} vibes.",
                f"❓ This one's a puzzle! The {emotion} energy is mixed. Could be true, could be cap.",
                f"🎲 I'm drawing a blank! Your statement is ambiguous. Need more evidence!"
            ]
        
        return np.random.choice(explanations)
    
    else:
        # Serious mode: logical, analytical explanations
        if classification == "Likely True":
            explanation = f"The statement appears truthful. "
            if abs(polarity) < 0.3:
                explanation += "The neutral sentiment suggests factual content. "
            if not exaggeration_keywords:
                explanation += "No exaggeration keywords detected. "
            explanation += f"Emotion detected: {emotion.capitalize()}."
            
        elif classification == "Exaggeration":
            explanation = f"The statement shows signs of exaggeration. "
            if exaggeration_keywords:
                explanation += f"Keywords detected: {', '.join(exaggeration_keywords[:3])}. "
            if analysis_result["exaggeration_score"] > 50:
                explanation += "Multiple intensifying words suggest overstated claims. "
            explanation += f"Emotional tone: {emotion}."
            
        else:  # Uncertain
            explanation = "The statement's veracity is unclear. "
            explanation += "Mixed signals from sentiment and language use. "
            explanation += f"Detected emotion: {emotion}. "
            explanation += "More context needed for confident assessment."
        
        return explanation


# ============================================================================
# STREAMLIT UI
# ============================================================================

def main():
    """Main Streamlit application"""
    
    # Page configuration
    st.set_page_config(
        page_title="Truth or Cap AI 🤖",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Custom CSS for styling
    st.markdown("""
    <style>
        .main-title {
            text-align: center;
            font-size: 3em;
            font-weight: bold;
            color: #FF6B6B;
            margin-bottom: 10px;
        }
        .subtitle {
            text-align: center;
            font-size: 1.2em;
            color: #666;
            margin-bottom: 30px;
        }
        .result-box {
            padding: 20px;
            border-radius: 10px;
            margin-top: 20px;
            font-size: 1.1em;
        }
        .result-true {
            background-color: #90EE90;
            border-left: 5px solid #228B22;
        }
        .result-exaggeration {
            background-color: #FFFFE0;
            border-left: 5px solid #FFD700;
        }
        .result-uncertain {
            background-color: #FFB6C1;
            border-left: 5px solid #DC143C;
        }
        .metric-box {
            background-color: #f0f0f0;
            padding: 15px;
            border-radius: 8px;
            margin: 10px 0;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown('<div class="main-title">Truth or Cap AI 🤖</div>', unsafe_allow_html=True)
    st.markdown('<div class="subtitle">Detect Lies, Exaggerations & Uncertain Statements</div>', unsafe_allow_html=True)
    
    # Sidebar settings
    st.sidebar.header("⚙️ Settings")
    
    # Mode toggle
    is_fun_mode = st.sidebar.checkbox("🎪 Fun Mode", value=True, help="Enable witty explanations", key="fun_mode_toggle")
    
    # History toggle
    show_history = st.sidebar.checkbox("📜 Show History", value=False, help="Display analysis history", key="history_toggle")
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### About This App")
    st.sidebar.info(
        """
        **Truth or Cap AI** uses natural language processing to analyze statements.
        
        It detects:
        - 🎯 Truth levels
        - 😊 Emotions
        - 📊 Confidence scores
        - 💬 Explanations
        
        Perfect for fun analysis, not scientific truth determination!
        """
    )
    
    # Initialize session state
    if "history" not in st.session_state:
        st.session_state.history = []
    
    # Main input section
    st.markdown("### 📝 Enter Your Statement")
    
    col1, col2 = st.columns([4, 1])
    
    with col1:
        user_input = st.text_area(
            "Type a sentence to analyze:",
            placeholder="Example: I totally worked out for 5 hours straight today!",
            height=100,
            label_visibility="collapsed",
            key="user_input_area"
        )
    
    with col2:
        analyze_button = st.button(
            "🔍 Analyze",
            use_container_width=True,
            help="Click to analyze the statement",
            key="analyze_btn"
        )
    
    # Analysis
    if analyze_button:
        if not user_input.strip():
            st.error("⚠️ Please enter a statement to analyze!")
        else:
            # Show loading spinner
            with st.spinner("🤔 Analyzing your statement..."):
                # Calculate truth score
                results = calculate_truth_score(user_input)
            
            # Add to history
            st.session_state.history.insert(0, {
                "text": user_input,
                "results": results,
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
            
            # Display results
            st.markdown("### 📊 Analysis Results")
            
            # Determine color based on classification
            if results["classification"] == "Likely True":
                result_class = "result-true"
            elif results["classification"] == "Exaggeration":
                result_class = "result-exaggeration"
            else:
                result_class = "result-uncertain"
            
            # Main result box
            result_html = f"""
            <div class="result-box {result_class}">
                <h2>{results['emoji']} {results['classification']}</h2>
                <p>This statement appears to be <strong>{results['classification'].lower()}</strong></p>
            </div>
            """
            st.markdown(result_html, unsafe_allow_html=True)
            
            # Metrics in columns
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric(
                    "🎯 Truth Score",
                    f"{results['truth_score']}%",
                    delta=None
                )
            
            with col2:
                st.metric(
                    "😊 Emotion",
                    results['emotion'].capitalize(),
                    delta=f"{results['confidence']}% confidence" if results['confidence'] else None
                )
            
            with col3:
                st.metric(
                    "📊 Sentiment",
                    f"{results['sentiment_score']}/100",
                    delta=None
                )
            
            with col4:
                st.metric(
                    "⚠️ Exaggeration",
                    f"{results['exaggeration_score']}/100",
                    delta=None
                )
            
            # Exaggeration keywords
            if results["exaggeration_keywords"]:
                st.warning(
                    f"🚨 **Exaggeration Keywords Detected:** {', '.join(results['exaggeration_keywords'])}"
                )
            
            # Explanation
            st.markdown("### 💬 Explanation")
            explanation = generate_explanation(results, is_fun_mode=is_fun_mode)
            st.info(explanation)
            
            # Detailed breakdown (expander)
            with st.expander("📈 Detailed Analysis Breakdown"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write("**Sentiment Analysis:**")
                    st.write(f"- Polarity Score: {results['polarity']:.2f}")
                    st.write(f"- Sentiment Score: {results['sentiment_score']}/100")
                
                with col2:
                    st.write("**Exaggeration Analysis:**")
                    st.write(f"- Exaggeration Score: {results['exaggeration_score']}/100")
                    if results['exaggeration_keywords']:
                        st.write(f"- Keywords: {', '.join(results['exaggeration_keywords'])}")
                    else:
                        st.write("- Keywords: None detected")
    
    # History section
    if show_history and st.session_state.history:
        st.markdown("---")
        st.markdown("### 📜 Analysis History")
        
        for idx, item in enumerate(st.session_state.history[:10], 1):  # Show last 10
            with st.expander(f"{idx}. {item['text'][:50]}... ({item['timestamp']})"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.write(f"**Classification:** {item['results']['classification']}")
                
                with col2:
                    st.write(f"**Truth Score:** {item['results']['truth_score']}%")
                
                with col3:
                    st.write(f"**Emotion:** {item['results']['emotion'].capitalize()}")
                
                st.write(f"**Full Text:** {item['text']}")


main()
