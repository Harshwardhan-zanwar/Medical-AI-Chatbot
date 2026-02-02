"""Flask application for Medical Chatbot."""
from flask import Flask
from config import FLASK_HOST, FLASK_PORT, FLASK_DEBUG
from src.routes import api_bp

app = Flask(__name__)

# Register blueprints
app.register_blueprint(api_bp)

if __name__ == '__main__':
    print(f"Starting Flask server on {FLASK_HOST}:{FLASK_PORT}")
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)
