# Token Counter Flask App

A simple and intuitive Flask application that helps you understand how AI models count tokens in text.

## What this app does:

1. **Simple Token Counting**: Counts words + punctuation marks (easy to understand)
2. **GPT Token Counting**: Uses the same tokenization as AI models like GPT-4
3. **Visual Breakdown**: Shows you exactly how the counting works
4. **Educational**: Helps you understand the difference between simple word counting and AI tokenization

## How to run the app:

### Step 1: Install dependencies
```bash
pip install -e .
```

### Step 2: Run the Flask app
```bash
python app.py
```

### Step 3: Open your browser
Go to: `http://localhost:5000`

## How it works:

### Simple Method (Easy to understand):
- Counts each word as 1 token
- Counts each punctuation mark as 1 token
- Example: "Hello, world!" = 3 tokens (2 words + 1 comma + 1 exclamation)

### GPT Method (How AI models actually count):
- Uses advanced tokenization that breaks words into smaller pieces
- More accurate for AI model token limits
- Example: "Hello, world!" might be 4-5 tokens due to subword tokenization

## Features:

- ✨ Beautiful, modern UI
- 📊 Real-time token counting
- 🔍 Detailed breakdown of how counting works
- 📝 Shows punctuation analysis
- 🎯 Educational explanations
- 💻 Responsive design

## Example Usage:

1. Enter text like: "The quick brown fox jumps over the lazy dog."
2. Click "Count Tokens"
3. See both simple and GPT token counts
4. Understand the difference and why it matters for AI models

## Why this matters:

When working with AI models like ChatGPT, understanding token limits is crucial. This app helps you:
- Estimate how much text you can send to AI models
- Understand why token counts differ from word counts
- Learn about subword tokenization
- Make better decisions about text length for AI interactions
