from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from models.cart import Cart
from models.product import Product

from extensions import db

cart_bp = Blueprint('cart', __name__)



@cart_bp.route('/cart', methods=['POST'])
@jwt_required()
def add_to_cart():

    current_user_id = get_jwt_identity()

    data = request.get_json()

    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)

    # Check product exists
    product = Product.query.get(product_id)

    if not product:
        return jsonify({
            "message": "Product not found"
        }), 404

    cart_item = Cart(
        user_id=current_user_id,
        product_id=product_id,
        quantity=quantity
    )

    db.session.add(cart_item)
    db.session.commit()

    return jsonify({
        "message": "Product added to cart"
    }), 201


@cart_bp.route('/cart', methods=['GET'])
@jwt_required()
def view_cart():

    current_user_id = get_jwt_identity()

    cart_items = Cart.query.filter_by(user_id=current_user_id).all()

    result = []

    for item in cart_items:
        product = Product.query.get(item.product_id)

        result.append({
            "cart_item_id": item.id,
            "product_name": product.name,
            "price": product.price,
            "quantity": item.quantity
        })

    return jsonify(result), 200