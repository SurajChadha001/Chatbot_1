from flask import Flask, request, jsonify, render_template
import os
from ml_models import TextGenerator, ImageGenerator

app = Flask(__name__)

# Initialize ML models
text_generator = TextGenerator()
image_generator = ImageGenerator()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/generate', methods=['POST'])
def generate_response():
    data = request.json
    user_input = data.get('message', '')
    response_type = data.get('type', 'text')  # 'text' or 'image'
    
    if not user_input:
        return jsonify({'error': 'No message provided'}), 400
    
    try:
        if response_type == 'text':
            response = text_generator.generate(user_input)
            return jsonify({'type': 'text', 'content': response})
        elif response_type == 'image':
            image_path = image_generator.generate(user_input)
            return jsonify({'type': 'image', 'content': image_path})
        else:
            return jsonify({'error': 'Invalid response type'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)