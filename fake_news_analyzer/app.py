from flask import Flask, request, jsonify, send_from_directory
from model import FakeNewsModel
import os

app = Flask(__name__, static_folder='static')
model = FakeNewsModel()

@app.route('/')
def index():
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

@app.route('/analyze', methods=['POST'])
def analyze():
    text = request.form.get('text', '')
    image = request.files.get('image')

    if not text:
        return jsonify({"error": "No text provided"}), 400

    result = model.analyze_text(text)
    
    # Image analysis (heuristic adjustment)
    if image:
        # In a real app we'd save and process the image
        img_score_shift = model.analyze_image(image)
        
        # Adjust probabilities based on image "analysis"
        # This is a mock interaction where image adds/subtracts confidence
        # We clamp values between 0 and 100
        result['real_prob'] = max(0, min(100, result['real_prob'] + img_score_shift))
        result['fake_prob'] = 100 - result['real_prob']
        
        # Re-evaluate label
        result['label'] = "REAL" if result['real_prob'] > result['fake_prob'] else "FAKE"
        
        # Round for display
        result['real_prob'] = round(result['real_prob'], 1)
        result['fake_prob'] = round(result['fake_prob'], 1)

    return jsonify(result)

if __name__ == '__main__':
    print("Starting Fake News Analyzer...")
    app.run(debug=True, port=5000)
