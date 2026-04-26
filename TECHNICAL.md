# Technical Documentation - Truth or Cap AI 🤖

## Project Overview

**Truth or Cap AI** is an NLP-powered Streamlit application that analyzes text statements to classify them as truthful, exaggerated, or uncertain. It uses a combination of sentiment analysis, keyword detection, and emotion recognition to generate a confidence score and explanation.

## Architecture

### System Components

```
┌─────────────────────────────────────────────────────────┐
│                  Streamlit UI Layer                      │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Input Box | Analyze Button | Settings Panel       │ │
│  │ Results Display | History | Detailed Breakdown    │ │
│  └────────────────────────────────────────────────────┘ │
└──────────────────────┬──────────────────────────────────┘
                       │
┌──────────────────────v──────────────────────────────────┐
│             Core Analysis Engine                         │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Text Preprocessing                                │ │
│  │ ├─ Lowercase conversion                           │ │
│  │ ├─ Tokenization                                   │ │
│  │ └─ Stop word handling                             │ │
│  └────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Analysis Modules                                  │ │
│  │ ├─ Sentiment Analysis (TextBlob)                 │ │
│  │ ├─ Exaggeration Detection (Keyword Matching)      │ │
│  │ ├─ Emotion Recognition (TextBlob + Transformers) │ │
│  │ └─ Truth Score Calculation (Weighted Sum)        │ │
│  └────────────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────────────┐ │
│  │ Explanation Generation                            │ │
│  │ ├─ Fun Mode (Witty responses)                     │ │
│  │ └─ Serious Mode (Logical analysis)                │ │
│  └────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

## Algorithm Details

### 1. Text Preprocessing

**Function:** `preprocess_text(text)`

**Process:**
```
Raw Text Input
    ↓
Convert to lowercase
    ↓
Tokenize into words
    ↓
Return (cleaned_text, tokens)
```

**Example:**
```python
Input:  "I've LITERALLY worked ALL DAY!"
Output: cleaned = "i've literally worked all day!"
        tokens = ["i've", "literally", "worked", "all", "day", "!"]
```

### 2. Exaggeration Detection

**Function:** `detect_exaggeration(text)`

**Keywords Detected:**
- Frequency words: "always", "never", "all the time", "constantly"
- Universal quantifiers: "everyone", "no one", "everybody", "nobody"
- Intensifiers: "literally", "absolutely", "completely", "totally"
- Time expressions: "whole day", "entire life", "forever"
- Quality superlatives: "best ever", "worst ever"

**Scoring:**
- Each keyword found: +20 points
- Maximum score: 80 (to leave room for other factors)

**Example:**
```
Text: "I literally worked all day and everyone was jealous!"
Keywords found: 3 (literally, all day, everyone)
Exaggeration Score: 60/100
```

### 3. Sentiment Analysis

**Function:** Uses TextBlob sentiment analysis

**Polarity Scale:** -1 to +1
- Negative (-1.0): "I hate this"
- Neutral (0.0): "The sky is blue"
- Positive (+1.0): "I love this"

**Conversion to Truth Score:**
```
Polarity -0.3 to +0.3  →  Sentiment Score: 70  (neutral = truthful)
Polarity > +0.3         →  Sentiment Score: 50  (positive = exaggerated)
Polarity < -0.3         →  Sentiment Score: 40  (negative = uncertain)
```

**Rationale:** Neutral, objective statements tend to be truthful. Highly emotional statements are more likely to be exaggerations or uncertain.

### 4. Emotion Detection

**Two-tier approach:**

**Tier 1: Hugging Face Transformers** (if available)
- Uses zero-shot classification
- Model: `facebook/bart-large-mnli`
- Detects: happy, sad, angry, nervous, neutral
- Returns confidence score

**Tier 2: TextBlob Fallback** (always available)
- Uses polarity and subjectivity
- Polarity: how positive/negative
- Subjectivity: how opinion-based

**Emotion Mapping (TextBlob):**
```
polarity > 0.5                          → happy
polarity < -0.5 & subjectivity > 0.6    → angry
polarity < -0.5 & subjectivity ≤ 0.6    → sad
polarity < -0.1                         → nervous
otherwise                               → neutral
```

### 5. Truth Score Calculation

**Weighted Combination:**
```
Final Score = (Sentiment Score × 0.40) + 
              ((100 - Exaggeration Score) × 0.40) + 
              (Emotion Confidence × 0.20)
```

**Weight Distribution:**
- Sentiment Analysis: 40%
- Exaggeration Detection: 40%
- Emotion Confidence: 20%

**Why these weights?**
- Sentiment & Exaggeration get equal weight as primary indicators
- Emotion confidence is secondary (supports but doesn't determine truth)

**Example Calculation:**
```
Sentiment Score: 50
Exaggeration Score: 60
Emotion Confidence: 75

Final = (50 × 0.4) + ((100-60) × 0.4) + (75 × 0.2)
      = 20 + 16 + 15
      = 51
      ≈ 50% (rounded to nearest 5)
```

### 6. Classification

**Rules:**
```
Score ≥ 70  →  "✅ Likely True"      (Green)
40 ≤ Score < 70  →  "🤔 Exaggeration"   (Yellow)
Score < 40  →  "❌ Uncertain"        (Red)
```

## File Structure

```
Truth or Cap AI/
│
├── 📄 app.py                     # Main Streamlit application
│   ├─ preprocess_text()          # Text cleaning
│   ├─ detect_exaggeration()      # Keyword-based detection
│   ├─ detect_emotion()           # Sentiment & emotion analysis
│   ├─ calculate_truth_score()    # Main scoring algorithm
│   ├─ generate_explanation()     # Generate explanations
│   └─ main()                     # Streamlit UI
│
├── 📄 config.py                  # Configuration (customizable)
│   ├─ EXAGGERATION_KEYWORDS      # Keyword list
│   ├─ EMOTIONS                   # Emotion labels
│   ├─ Scoring weights            # Algorithm tuning
│   └─ Classification thresholds  # Difficulty settings
│
├── 📄 test_demo.py               # Testing & demo script
│   ├─ demo_preprocessing()       # Test preprocessing
│   ├─ demo_exaggeration_detection()  # Test keywords
│   ├─ demo_emotion_detection()   # Test emotion
│   ├─ demo_full_analysis()       # Full pipeline test
│   └─ interactive_demo()         # Interactive testing
│
├── 📁 .streamlit/                # Streamlit configuration
│   └─ config.toml                # Theme & server settings
│
├── 📄 requirements.txt           # Python dependencies
├── 📄 README.md                  # Full documentation
├── 📄 QUICKSTART.md             # Getting started guide
└── 📄 TECHNICAL.md              # This file
```

## Customization Guide

### Adding Custom Keywords

**File:** `config.py`

```python
EXAGGERATION_KEYWORDS = [
    "always", "never",  # existing
    "your_keyword_here",  # add new ones
]
```

**Or modify in `app.py`:**
```python
def detect_exaggeration(text):
    exaggeration_keywords = [
        "always", "never", "your_keyword",  # modify here
    ]
```

### Adjusting Sensitivity

**Make app stricter:**
```python
# In app.py, calculate_truth_score()
TRUTH_THRESHOLD = 80  # Was 70 - harder to be "Likely True"
EXAGGERATION_THRESHOLD = 50  # Was 40
```

**Change scoring weights:**
```python
# Give exaggeration more weight
final_truth_score = (
    sentiment_score * 0.3 +           # 30% instead of 40%
    (100 - exaggeration_score) * 0.6 +  # 60% instead of 40%
    emotion_confidence * 0.1          # 10% instead of 20%
)
```

### Custom Explanations

**File:** `app.py`, `generate_explanation()` function

```python
if is_fun_mode:
    if classification == "Likely True":
        explanations = [
            "Your custom funny explanation here!",
            "Another fun explanation!",
        ]
    # ... more
```

### Add New Emotions

**Modify `detect_emotion_transformers()`:**
```python
candidate_labels = [
    "happy", "sad", "angry", "nervous", "neutral",
    "confused", "excited"  # add new emotions
]
```

## Advanced Extensions

### 1. Machine Learning Model

Replace keyword detection with trained classifier:

```python
def detect_exaggeration_ml(text, model):
    # Use trained ML model instead of keywords
    prediction = model.predict(text)
    return prediction
```

### 2. Fact-Checking Integration

```python
def check_facts(text):
    # Call fact-checking API (e.g., Google Fact Check API)
    # Compare statement against known facts
    return fact_check_results
```

### 3. Multi-language Support

```python
def translate_and_analyze(text, language):
    translated = translate(text, language)
    return analyze(translated)
```

### 4. Browser History Storage

```python
import json
def save_history(history):
    with open("history.json", "w") as f:
        json.dump(history, f)
```

### 5. API Endpoint

```python
from fastapi import FastAPI
app = FastAPI()

@app.post("/analyze")
def api_analyze(text: str):
    results = calculate_truth_score(text)
    return results
```

## Performance Considerations

### Optimization Tips

1. **Cache NLTK data:**
   ```python
   @st.cache_resource
   def load_nltk_data():
       nltk.download('punkt')
   ```

2. **Cache transformer model:**
   ```python
   @st.cache_resource
   def load_emotion_model():
       return pipeline("zero-shot-classification")
   ```

3. **Batch processing:**
   ```python
   def analyze_batch(texts):
       return [calculate_truth_score(t) for t in texts]
   ```

### Typical Runtime

- Simple text (< 100 chars): 10-50ms
- With transformers: 1-2 seconds (first run slower)
- NLTK download: 20-30 seconds (first run only)

## Limitations & Known Issues

### 1. Sarcasm Handling
**Issue:** Cannot detect sarcasm
```
Input: "Oh sure, I LOVE eating vegetables!"
Analysis: Detects as positive/happy
Should be: Sarcastic/uncertain
```

**Workaround:** Use more advanced models like RoBERTa with sarcasm detection

### 2. Context Dependency
**Issue:** Analyzes single statements without context
```
Input: "He's 6 feet tall"
Issue: Cannot verify without knowing who "he" is
```

### 3. Complex Negations
**Issue:** Struggles with double negatives
```
Input: "I'm not unhappy"
Analysis: May misinterpret as negative
```

### 4. Idiomatic Expressions
**Issue:** Treats idioms literally
```
Input: "It's raining cats and dogs"
Analysis: May flag as exaggeration
```

### 5. Emotional Intensity Nuance
**Issue:** Limited emotion granularity
```
Detected: happy (0-100%)
Missing: joy, excitement, contentment (different shades)
```

## Testing Strategy

### Unit Tests
```python
def test_exaggeration_detection():
    text = "I literally never ever will do this"
    score, keywords = detect_exaggeration(text)
    assert score > 50
    assert "literally" in keywords
```

### Integration Tests
```python
def test_full_analysis():
    text = "I'm so happy today!"
    results = calculate_truth_score(text)
    assert results["classification"] == "Likely True"
```

### User Testing
- Get feedback on accuracy
- Collect edge cases
- Validate explanations

## Deployment

### Local Development
```bash
streamlit run app.py
```

### Streamlit Cloud
```bash
# Push to GitHub
git push origin main

# Go to streamlit.io and deploy
```

### Docker
```dockerfile
FROM python:3.9
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD streamlit run app.py
```

## Troubleshooting Guide

| Issue | Cause | Solution |
|-------|-------|----------|
| NLTK not found | Missing data | Auto-downloads, or run `nltk.download()` |
| Slow on first run | Model loading | Transformers model large, normal |
| Transformers not working | Optional library | Falls back to TextBlob |
| Port 8501 in use | Another app running | Use `--server.port 8502` |
| History empty | Session reset | Data stored in session state |
| Emotion not detected | Language/format | Try clearer input |

## Future Roadmap

- [ ] Multi-language support
- [ ] Sarcasm detection module
- [ ] Fact-checking API integration
- [ ] Machine learning model training
- [ ] User accounts & persistence
- [ ] Mobile app version
- [ ] Real-time collaboration
- [ ] Browser extension
- [ ] API for third-party integration

## Contributing

To improve this project:

1. Test edge cases
2. Submit issues/ideas
3. Suggest new keywords
4. Improve explanations
5. Add languages/features

## References

### Libraries
- [TextBlob Documentation](https://textblob.readthedocs.io/)
- [NLTK Documentation](https://www.nltk.org/)
- [Streamlit API](https://docs.streamlit.io/)
- [Hugging Face Transformers](https://huggingface.co/transformers/)

### NLP Concepts
- Sentiment Analysis
- Named Entity Recognition
- Zero-shot Classification
- Tokenization & Lemmatization

### Research Papers
- "Automatically Predicting Deception in Adolescent Social Media Communications"
- "Detecting Exaggeration in Machine-Generated Text"

---

**For questions or improvements, feel free to modify and experiment!** 🚀
