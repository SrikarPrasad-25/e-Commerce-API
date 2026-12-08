from models.cart import Cart
from models.product import Product

def get_user_cart_items(user_id):
    cart_items = Cart.query.filter_by(user_id=user_id).all()

    result = []

    for item in cart_items:
        product = Product.query.get(item.product_id)

        result.append({
            "cart_item_id": item.id,
            "product_id": product.id,
            "product_name": product.name,
            "price": product.price,
            "quantity": item.quantity,
            "subtotal": product.price * item.quantity
        })

    return result