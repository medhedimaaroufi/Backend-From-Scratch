from flask import Flask, render_template
from dotenv import load_dotenv
import os

from models import db
from api.product import product_bp
from api.auth import auth_bp

from utils.jwt_utils import jwt_required


load_dotenv()

app = Flask(__name__)

app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

# Register Blueprint
app.register_blueprint(product_bp, url_prefix="/api/products")
app.register_blueprint(auth_bp, url_prefix="/api/auth")

@app.route("/")
def intro():
    return "Hello Engineers!"

@app.route("/home")
@jwt_required
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)