# Quick Start Guide - Truth or Cap AI 🤖

## 🚀 Get Started in 3 Minutes

### Step 1: Install Dependencies
Open PowerShell/Terminal in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 2: Run the App
```bash
streamlit run app.py
```

### Step 3: Open in Browser
The app will automatically open at `http://localhost:8501`

---

## 💡 Usage Examples

### Example 1: Testing Exaggeration
**Input:** "I've literally been working all day, every single person I know is tired too!"

**Expected Output:**
- Classification: 🤔 Exaggeration
- Truth Score: ~45%
- Keywords: literally, all day, every single person
- Emotion: Neutral/Tired

### Example 2: Testing Likely True
**Input:** "I drank water this morning."

**Expected Output:**
- Classification: ✅ Likely True
- Truth Score: ~75%
- Keywords: None
- Emotion: Neutral

### Example 3: Testing Uncertain
**Input:** "It was amazing."

**Expected Output:**
- Classification: ❌ Uncertain
- Truth Score: ~50%
- Keywords: None
- Emotion: Happy

---

## 🎮 Features to Try

1. **Toggle Fun Mode** - Check sidebar to switch explanations
2. **Enable History** - See past analyses in expandable sections
3. **View Detailed Breakdown** - Click "Detailed Analysis Breakdown" for metrics
4. **Color Coding** - Notice green/yellow/red results

---

## 🔧 Customization Tips

### Change Exaggeration Keywords
Edit `app.py`, find `detect_exaggeration()` function:
```python
exaggeration_keywords = [
    "always", "never", "literally", # ... add more here
]
```

### Adjust Difficulty
Modify classification thresholds in `calculate_truth_score()`:
```python
if final_truth_score >= 70:  # Change 70 to make it harder/easier
```

### Change Emotions to Detect
Edit `detect_emotion_transformers()` candidate labels:
```python
candidate_labels = ["happy", "sad", "angry", "nervous", "neutral"]
```

---

## ❓ FAQ

**Q: Why does some analysis seem wrong?**
A: The app uses heuristics and pattern matching. Complex language, sarcasm, and context can fool it.

**Q: Can I use this to detect real lies?**
A: No! This is for entertainment. Real lie detection requires professional expertise.

**Q: What if it doesn't detect NLTK data?**
A: The app auto-downloads it. If issues persist:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

**Q: How do I stop the app?**
A: Press `Ctrl+C` in the terminal.

**Q: Can I share this?**
A: Yes! It's a fun educational project. Share it with friends!

---

## 📊 What Each Score Means

| Score | Classification | Meaning |
|-------|---|---|
| 80-100 | ✅ Likely True | High confidence it's truthful |
| 70-79 | ✅ Likely True | Appears truthful |
| 60-69 | 🤔 Exaggeration | Probably exaggerated |
| 40-59 | 🤔 Exaggeration | Mixed signals |
| 20-39 | ❌ Uncertain | Possibly false |
| 0-19 | ❌ Uncertain | Likely uncertain/false |

---

## 🎯 Project Structure

```
Truth or Cap AI/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── README.md             # Full documentation
└── QUICKSTART.md         # This file
```

---

## 🐛 Troubleshooting

**Port 8501 already in use?**
```bash
streamlit run app.py --server.port 8502
```

**ImportError for transformers?**
This is optional. The app still works with TextBlob fallback.

**Slow first run?**
The app downloads language models on first use. This is normal!

---

**Ready? Type `streamlit run app.py` and have fun! 🎉**
