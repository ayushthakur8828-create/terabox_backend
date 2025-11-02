from flask import Flask, request, jsonify
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return jsonify({"status": "online", "message": "TeraBox API"})

@app.route('/api/test')
def test():
    return jsonify({"status": "working", "message": "API is running"})

@app.route('/api/get-info', methods=['POST'])
def get_info():
    return jsonify({
        "success": True,
        "title": "Test Video",
        "directLink": "https://commondatastorage.googleapis.com/gtv-videos-bucket/sample/BigBuckBunny.mp4"
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port)