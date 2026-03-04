from flask import Blueprint, request, jsonify, current_app, make_response
import os
from utils.jwt_utils import create_access_token

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    username = data.get("username")
    password = data.get("password")

    # Load admin credentials from .env
    admin_user = os.getenv("ADMIN_USER")
    admin_pass = os.getenv("ADMIN_PASS")
    token_name = os.getenv("TOKEN_NAME", "access_token")

    if not username or not password:
        return jsonify({"error": "Missing username or password"}), 400

    if username == admin_user and password == admin_pass:
        # Create JWT token
        token = create_access_token(user_id=1)  # Hardcoded user_id for simplicity
        response = make_response(jsonify({"message": "Login successful"}))
        response.set_cookie(
            token_name,
            token,
            httponly=True,        # prevents JS access
            samesite="Strict",    # cookie sent only to your site
            secure=False          # True if HTTPS
        )
        return response
    else:
        return jsonify({"error": "Invalid credentials"}), 401