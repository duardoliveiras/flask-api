
from flask import Blueprint, send_from_directory

from app.config.config import TEMPLATE_DIR


pages_bp = Blueprint('pages', __name__)

@pages_bp.route("/")
def index():
    return send_from_directory(path="index.html", directory=TEMPLATE_DIR)