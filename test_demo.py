"""
Testing/Demo script for Truth or Cap AI
Run individual functions and test the analysis without Streamlit UI
"""

import sys
sys.path.insert(0, '.')

from app import (
    preprocess_text,
    detect_exaggeration,
    detect_emotion,
    calculate_truth_score,
    generate_explanation
)

# Test sentences
TEST_SENTENCES = [
    "I went to the gym today.",
    "I literally worked out for 10 hours straight!",
    "Everyone knows this is the best movie ever made.",
    "The weather is nice.",
    "I'm absolutely devastated about this situation.",
    "It was interesting.",
    "I've never been happier in my entire life!",
    "That's totally not what happened.",
    "I think maybe it could be true.",
    "This is definitely the worst day ever!"
]


def demo_preprocessing():
    """Demonstrate text preprocessing"""
    print("\n" + "="*70)
    print("DEMO 1: TEXT PREPROCESSING")
    print("="*70)
    
    test_text = "I've LITERALLY worked ALL DAY!"
    cleaned, tokens = preprocess_text(test_text)
    
    print(f"Original: {test_text}")
    print(f"Cleaned: {cleaned}")
    print(f"Tokens: {tokens}")


def demo_exaggeration_detection():
    """Demonstrate exaggeration detection"""
    print("\n" + "="*70)
    print("DEMO 2: EXAGGERATION DETECTION")
    print("="*70)
    
    test_sentences = [
        "I worked out today.",
        "I literally worked out all day!",
        "Everyone knows I'm the best!",
        "No one has ever worked harder than me."
    ]
    
    for sentence in test_sentences:
        cleaned_text, _ = preprocess_text(sentence)
        score, keywords = detect_exaggeration(cleaned_text)
        print(f"\nText: {sentence}")
        print(f"Score: {score}/100")
        if keywords:
            print(f"Keywords: {', '.join(keywords)}")
        else:
            print("Keywords: None")


def demo_emotion_detection():
    """Demonstrate emotion detection"""
    print("\n" + "="*70)
    print("DEMO 3: EMOTION DETECTION")
    print("="*70)
    
    test_sentences = [
        "I'm so happy today!",
        "This makes me really sad.",
        "I'm absolutely furious!",
        "I'm a bit nervous about this.",
        "The sky is blue."
    ]
    
    for sentence in test_sentences:
        emotion, confidence = detect_emotion(sentence)
        print(f"\nText: {sentence}")
        print(f"Emotion: {emotion.capitalize()}")
        print(f"Confidence: {confidence}%")


def demo_full_analysis():
    """Run full truth score analysis on all test sentences"""
    print("\n" + "="*70)
    print("DEMO 4: FULL TRUTH SCORE ANALYSIS")
    print("="*70)
    
    for sentence in TEST_SENTENCES:
        print(f"\n{'-'*70}")
        print(f"📝 Input: {sentence}")
        print(f"{'-'*70}")
        
        results = calculate_truth_score(sentence)
        
        print(f"✅ Classification: {results['classification']} {results['emoji']}")
        print(f"🎯 Truth Score: {results['truth_score']}%")
        print(f"😊 Emotion: {results['emotion'].capitalize()} ({results['confidence']}%)")
        print(f"📊 Sentiment Score: {results['sentiment_score']}/100")
        print(f"⚠️  Exaggeration Score: {results['exaggeration_score']}/100")
        
        if results['exaggeration_keywords']:
            print(f"🔑 Keywords: {', '.join(results['exaggeration_keywords'])}")


def demo_explanations():
    """Generate explanations in both modes"""
    print("\n" + "="*70)
    print("DEMO 5: EXPLANATION GENERATION")
    print("="*70)
    
    # Analyze a test sentence
    sentence = "I literally worked all day and I'm absolutely exhausted!"
    results = calculate_truth_score(sentence)
    
    print(f"\nAnalyzing: {sentence}")
    print(f"Classification: {results['classification']}\n")
    
    # Fun mode
    print("FUN MODE EXPLANATION:")
    fun_explanation = generate_explanation(results, is_fun_mode=True)
    print(f"  {fun_explanation}")
    
    # Serious mode
    print("\nSERIOUS MODE EXPLANATION:")
    serious_explanation = generate_explanation(results, is_fun_mode=False)
    print(f"  {serious_explanation}")


def interactive_demo():
    """Interactive mode - analyze user input"""
    print("\n" + "="*70)
    print("INTERACTIVE DEMO")
    print("="*70)
    print("\nEnter statements to analyze (type 'exit' to quit)\n")
    
    while True:
        user_input = input("📝 Enter statement: ").strip()
        
        if user_input.lower() == 'exit':
            print("Goodbye! 👋")
            break
        
        if not user_input:
            print("⚠️  Please enter something!\n")
            continue
        
        # Analyze
        results = calculate_truth_score(user_input)
        
        # Display results
        print(f"\n{'─'*60}")
        print(f"{results['emoji']} {results['classification']}")
        print(f"{'─'*60}")
        print(f"Truth Score: {results['truth_score']}%")
        print(f"Emotion: {results['emotion'].capitalize()} ({results['confidence']}%)")
        print(f"Exaggeration Score: {results['exaggeration_score']}/100")
        
        if results['exaggeration_keywords']:
            print(f"Keywords: {', '.join(results['exaggeration_keywords'])}")
        
        # Fun mode explanation
        print(f"\n💬 Fun Explanation:")
        fun_exp = generate_explanation(results, is_fun_mode=True)
        print(f"  {fun_exp}")
        
        # Serious mode explanation
        print(f"\n📖 Serious Explanation:")
        serious_exp = generate_explanation(results, is_fun_mode=False)
        print(f"  {serious_exp}")
        
        print()


def main():
    """Run all demos"""
    print("\n" + "="*70)
    print("TRUTH OR CAP AI - TESTING & DEMO SCRIPT")
    print("="*70)
    
    print("\n📋 Available Demos:")
    print("1. Text Preprocessing")
    print("2. Exaggeration Detection")
    print("3. Emotion Detection")
    print("4. Full Analysis on Test Sentences")
    print("5. Explanation Generation")
    print("6. Interactive Mode")
    print("0. Run All Demos")
    
    choice = input("\nEnter choice (0-6): ").strip()
    
    if choice == "1":
        demo_preprocessing()
    elif choice == "2":
        demo_exaggeration_detection()
    elif choice == "3":
        demo_emotion_detection()
    elif choice == "4":
        demo_full_analysis()
    elif choice == "5":
        demo_explanations()
    elif choice == "6":
        interactive_demo()
    elif choice == "0":
        demo_preprocessing()
        demo_exaggeration_detection()
        demo_emotion_detection()
        demo_full_analysis()
        demo_explanations()
    else:
        print("Invalid choice!")
    
    print("\n" + "="*70)
    print("To run the full Streamlit app, use: streamlit run app.py")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
