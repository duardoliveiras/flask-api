from flask import Flask
from flask_cors import CORS
from app.http.routes import pages_bp

# Blueprints

app = Flask(__name__)
CORS(app)


app.register_blueprint(pages_bp)