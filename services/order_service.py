from models.cart import Cart
from models.product import Product
from models.order import Order, OrderItem
from extensions import db

def calculate_cart_total(cart_items):
    total_price = 0

    for item in cart_items:
        product = Product.query.get(item.product_id)
        total_price += product.price * item.quantity

    return total_price


def create_order_from_cart(user_id):
    cart_items = Cart.query.filter_by(user_id=user_id).all()

    if not cart_items:
        return None

    total_price = calculate_cart_total(cart_items)

    order = Order(
        user_id=user_id,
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

    return order