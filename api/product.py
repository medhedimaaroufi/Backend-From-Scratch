from flask import Blueprint, request, jsonify
from models import Product, db
from utils.jwt_utils import jwt_required

product_bp = Blueprint("product_bp", __name__)

# ---------------------------
# GET ALL PRODUCTS
# ---------------------------
@product_bp.route("/", methods=["GET"])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])


# ---------------------------
# GET ONE PRODUCT
# ---------------------------
@product_bp.route("/<int:id>", methods=["GET"])
def get_product(id):
    product = Product.query.get_or_404(id)
    return jsonify(product.to_dict())


# ---------------------------
# CREATE PRODUCT
# ---------------------------
@product_bp.route("/", methods=["POST"])
def create_product():
    data = request.json

    if not data.get("name") or not data.get("price"):
        return jsonify({"error": "Missing fields"}), 400

    new_product = Product(
        name=data["name"],
        price=data["price"]
    )

    db.session.add(new_product)
    db.session.commit()

    return jsonify({"message": "Product created"}), 201


# ---------------------------
# UPDATE PRODUCT
# ---------------------------
@product_bp.route("/<int:id>", methods=["PUT"])
def update_product(id):
    product = Product.query.get_or_404(id)
    data = request.json

    product.name = data.get("name", product.name)
    product.price = data.get("price", product.price)

    db.session.commit()

    return jsonify({"message": "Product updated"})


# ---------------------------
# DELETE PRODUCT
# ---------------------------
@product_bp.route("/<int:id>", methods=["DELETE"])
def delete_product(id):
    product = Product.query.get_or_404(id)

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "Product deleted"})