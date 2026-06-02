from flask import Flask, render_template, request, jsonify
import re

app = Flask(__name__)

def generate_text(prompt):
    """Simple NLP text generation based on input"""
    templates = {
        'greeting': 'Hello! {text} is a great topic to discuss.',
        'question': 'That is an interesting question about {text}. Let me think about it...',
        'statement': '{text} is certainly important. Here are some related thoughts: This topic deserves more attention.',
        'default': 'Processing: {text}. This is a valuable input.'
    }
    
    prompt_lower = prompt.lower()
    
    if any(word in prompt_lower for word in ['hello', 'hi', 'hey']):
        return templates['greeting'].format(text=prompt)
    elif prompt.strip().endswith('?'):
        return templates['question'].format(text=prompt.rstrip('?'))
    else:
        return templates['statement'].format(text=prompt)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    input_text = data.get('text', '').strip()
    
    if not input_text:
        return jsonify({'error': 'Please enter some text'}), 400
    
    output = generate_text(input_text)
    return jsonify({'output': output})

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    input_text = data.get('text', '').strip()
    
    if not input_text:
        return jsonify({'error': 'Please enter some text'}), 400
    
    analysis = {
        'character_count': len(input_text),
        'word_count': len(input_text.split()),
        'sentence_count': len(re.split(r'[.!?]+', input_text)),
        'average_word_length': round(len(input_text) / len(input_text.split()), 2) if input_text.split() else 0
    }
    
    return jsonify(analysis)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
