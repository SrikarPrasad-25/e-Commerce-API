from flask import Blueprint, request, jsonify
from models.product import Product
from extensions import db

product_bp = Blueprint('products', __name__)


@product_bp.route('/products', methods=['POST'])
def add_product():

    data = request.get_json()

    product = Product(
        name=data.get('name'),
        description=data.get('description'),
        price=data.get('price'),
        stock=data.get('stock')
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({
        "message": "Product added successfully"
    }), 201


@product_bp.route('/products', methods=['GET'])
def get_products():

    products = Product.query.all()

    product_list = []

    for product in products:
        product_list.append({
            "id": product.id,
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "stock": product.stock
        })

    return jsonify(product_list), 200