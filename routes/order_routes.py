from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity

from models.cart import Cart
from models.product import Product
from models.order import Order, OrderItem
from extensions import db

order_bp = Blueprint('orders', __name__)


@order_bp.route('/orders', methods=['POST'])
@jwt_required()
def place_order():

    current_user_id = get_jwt_identity()

    cart_items = Cart.query.filter_by(user_id=current_user_id).all()

    if not cart_items:
        return jsonify({
            "message": "Cart is empty"
        }), 400

    total_price = 0

    for item in cart_items:
        product = Product.query.get(item.product_id)
        total_price += product.price * item.quantity

    order = Order(
        user_id=current_user_id,
        total_price=total_price
    )

    db.session.add(order)
    db.session.commit()

    for item in cart_items:
        product = Product.query.get(item.product_id)

        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=item.quantity,
            price=product.price
        )

        db.session.add(order_item)
        db.session.delete(item)

    db.session.commit()

    return jsonify({
        "message": "Order placed successfully",
        "order_id": order.id,
        "total_price": total_price
    }), 201


@order_bp.route('/orders', methods=['GET'])
@jwt_required()
def order_history():

    current_user_id = get_jwt_identity()

    orders = Order.query.filter_by(
        user_id=current_user_id
    ).all()

    result = []

    for order in orders:

        order_items = OrderItem.query.filter_by(
            order_id=order.id
        ).all()

        items = []

        for item in order_items:

            product = Product.query.get(item.product_id)

            items.append({
                "product_name": product.name,
                "quantity": item.quantity,
                "price": item.price
            })

        result.append({
            "order_id": order.id,
            "total_price": order.total_price,
            "items": items
        })

    return jsonify(result), 200
