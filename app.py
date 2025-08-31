from flask import Flask, render_template, request, jsonify
import tiktoken

app = Flask(__name__)

def count_tokens_simple(text):
    """
    Simple token counting method that splits by spaces and common punctuation.
    This is a basic approach to help you understand tokenization.
    """
    # Remove extra whitespace and split by spaces
    words = text.strip().split()
    
    # Count each word as a token
    word_tokens = len(words)
    
    # Count punctuation marks as separate tokens
    punctuation = ['.', ',', '!', '?', ';', ':', '"', "'", '(', ')', '[', ']', '{', '}']
    punctuation_tokens = sum(text.count(p) for p in punctuation)
    
    return word_tokens + punctuation_tokens

def count_tokens_gpt(text):
    """
    Use tiktoken to count tokens the way GPT models do it.
    This is more accurate for AI model token limits.
    """
    # Use GPT-4 tokenizer (closest to what most AI models use)
    encoding = tiktoken.encoding_for_model("gpt-4")
    tokens = encoding.encode(text)
    return len(tokens)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/count_tokens', methods=['POST'])
def count_tokens():
    text = request.form.get('text', '')
    
    if not text.strip():
        return jsonify({
            'error': 'Please enter some text to analyze.'
        })
    
    # Get both counting methods
    simple_count = count_tokens_simple(text)
    gpt_count = count_tokens_gpt(text)
    
    # Break down the simple counting for explanation
    words = text.strip().split()
    punctuation = ['.', ',', '!', '?', ';', ':', '"', "'", '(', ')', '[', ']', '{', '}']
    punctuation_breakdown = {p: text.count(p) for p in punctuation if text.count(p) > 0}
    
    return jsonify({
        'text': text,
        'simple_count': simple_count,
        'gpt_count': gpt_count,
        'word_count': len(words),
        'punctuation_breakdown': punctuation_breakdown,
        'total_punctuation': sum(punctuation_breakdown.values()),
        'explanation': {
            'simple_method': f"Simple method: {len(words)} words + {sum(punctuation_breakdown.values())} punctuation marks = {simple_count} tokens",
            'gpt_method': f"GPT method: Uses advanced tokenization (like AI models do) = {gpt_count} tokens",
            'difference': f"Difference: GPT method counts {gpt_count - simple_count} more tokens due to subword tokenization"
        }
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
