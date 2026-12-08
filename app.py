from flask import Flask
from config import Config
from extensions import db
from flask_cors import CORS

from models.user import User
from models.product import Product
from models.cart import Cart

from routes.auth_routes import auth_bp
from routes.product_routes import product_bp
from routes.cart_routes import cart_bp

from flask_jwt_extended import JWTManager

from models.order import Order, OrderItem
from routes.order_routes import order_bp

from flask_cors import CORS


app = Flask(__name__)

CORS(app)

app.config.from_object(Config)

# app.config['JWT_SECRET_KEY'] = 'super-secret-key'
app.config.from_object(Config)

db.init_app(app)

jwt = JWTManager(app)

app.register_blueprint(auth_bp)
app.register_blueprint(product_bp)
app.register_blueprint(cart_bp)
app.register_blueprint(order_bp)

@app.route('/')
def home():
    return "E-commerce API Running"

if __name__ == '__main__':
    with app.app_context():
        db.create_all()

    app.run(debug=True)