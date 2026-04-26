# Truth or Cap AI 🤖 - Lie Detector Chat

A fun, interactive Streamlit web app that analyzes text to determine if statements are truthful, exaggerated, or uncertain using Natural Language Processing (NLP).

## Features

✨ **Core Features:**
- 🎯 **Truth Detection** - Classifies statements as "Likely True", "Exaggeration", or "Uncertain"
- 😊 **Emotion Detection** - Identifies emotions (happy, sad, angry, nervous, neutral)
- 📊 **Confidence Scores** - Provides 0-100% confidence ratings
- 💬 **Explanations** - AI-generated explanations for each analysis

🎪 **Advanced Features:**
- **Fun Mode** - Get witty, humorous explanations
- **Serious Mode** - Get logical, analytical explanations
- 📜 **History Tracking** - Keep track of previous analyses
- 🎨 **Color-Coded Results** - Green (True), Yellow (Exaggeration), Red (Uncertain)

## Technical Stack

- **Frontend:** Streamlit
- **NLP Analysis:** TextBlob, NLTK
- **Emotion Detection:** Hugging Face Transformers (optional)
- **Python Version:** 3.8+

## Installation

### 1. Clone/Download the Project
```bash
cd "f:\Projects\Truth or Cap AI"
```

### 2. Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

The first run will automatically download required NLTK data (punkt, stopwords).

## Running the App

### Option 1: Using Streamlit CLI (Recommended)
```bash
streamlit run app.py
```

The app will open in your default browser at `http://localhost:8501`

### Option 2: Python
```bash
python -m streamlit run app.py
```

## How to Use

1. **Enter Text:** Type or paste a sentence in the text area
2. **Analyze:** Click the "🔍 Analyze" button
3. **View Results:**
   - Truth classification with emoji
   - Emotion detected
   - Confidence percentage
   - AI-generated explanation
   - Exaggeration keywords (if any)
4. **Toggle Modes:** Use sidebar to switch between Fun/Serious modes
5. **View History:** Enable "Show History" in settings to see previous analyses

## Example Statements to Try

**Likely True:**
- "I had coffee this morning"
- "The sky is blue on sunny days"

**Exaggeration:**
- "I worked out for 5 hours straight today!"
- "I've told you a million times!"

**Uncertain:**
- "Something happened"
- "It was interesting"

## Code Structure

### Core Functions

```python
preprocess_text(text)           # Clean and tokenize input
detect_exaggeration(text)       # Find exaggeration keywords
detect_emotion(text)            # Analyze emotional tone
calculate_truth_score(text)     # Generate comprehensive analysis
generate_explanation(results)   # Create user-friendly explanation
main()                          # Streamlit UI
```

### Analysis Process

1. **Preprocessing:** Convert text to lowercase and tokenize
2. **Sentiment Analysis:** Use TextBlob to analyze polarity
3. **Exaggeration Detection:** Search for intensity keywords
4. **Emotion Recognition:** Detect emotional tone
5. **Score Calculation:** Combine all signals into truth percentage
6. **Classification:** Map score to True/Exaggeration/Uncertain
7. **Explanation:** Generate contextual explanation

## Algorithm Details

### Truth Score Calculation
```
Final Truth Score = (Sentiment Score × 0.4) + 
                    (Anti-Exaggeration Score × 0.4) + 
                    (Emotion Confidence × 0.2)
```

### Classification Rules
- **≥ 70%** → "Likely True" (Green) ✅
- **40-69%** → "Exaggeration" (Yellow) 🤔
- **< 40%** → "Uncertain" (Red) ❌

### Exaggeration Keywords
Detects: always, never, literally, everyone, no one, whole day, entire life, best ever, worst ever, absolutely, completely, totally, definitely, nobody, everybody, all the time, forever

## Customization

### Add More Exaggeration Keywords
Edit the `detect_exaggeration()` function:
```python
exaggeration_keywords = [
    "always", "never", # ... add more keywords here
]
```

### Adjust Scoring Weights
In `calculate_truth_score()`:
```python
final_truth_score = (
    sentiment_score * 0.4 +        # Adjust weights
    (100 - exaggeration_score) * 0.4 +
    emotion_confidence * 0.2
)
```

### Modify Explanations
Edit the dictionaries in `generate_explanation()` to customize responses.

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | 1.32.0 | Web app framework |
| textblob | 0.17.1 | Sentiment analysis |
| nltk | 3.8.1 | Text tokenization & processing |
| transformers | 4.35.0 | Emotion detection (optional) |
| torch | 2.0.1 | ML backend for transformers |
| numpy | 1.24.3 | Numerical operations |
| pandas | 2.0.3 | Data handling |

## Troubleshooting

### NLTK Data Missing
**Error:** `LookupError: Resource punkt not found`

**Solution:** The app auto-downloads NLTK data on first run. If it fails:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

### Transformers Not Working
**Error:** Emotion detection not available

**Solution:** Install transformers (optional for enhanced emotion detection):
```bash
pip install transformers torch
```

### Port Already in Use
**Error:** `Address already in use: ('127.0.0.1', 8501)`

**Solution:** Run on different port:
```bash
streamlit run app.py --server.port 8502
```

## Important Notes

⚠️ **Disclaimer:** This app uses ML heuristics for entertainment purposes. It should NOT be used for:
- Legal truth verification
- Clinical diagnosis
- Security/fraud detection
- Official credibility assessments

🔍 **How Accurate Is It?**
- Works best for exaggerated statements
- Struggles with sarcasm and irony
- Requires clear language patterns
- Not suitable for complex narratives

## Future Enhancements

- [ ] Multi-language support
- [ ] Sarcasm detection
- [ ] Machine learning model training on labeled data
- [ ] Export analysis history to CSV
- [ ] API endpoint for programmatic access
- [ ] User accounts and leaderboards
- [ ] Integration with fact-checking APIs

## License

This project is open source and available for educational purposes.

## Author

Created as a fun NLP learning project!

---

**Enjoy analyzing statements! 🎉**
