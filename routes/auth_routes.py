from flask import Blueprint, request, jsonify
from models.user import User
from extensions import db
import bcrypt
from flask_jwt_extended import create_access_token
from flask_jwt_extended import jwt_required, get_jwt_identity  #Protects route, Gets logged-in user ID
#JWT token- Verifies user


auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():

    data = request.get_json()

    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    # Hash password
    hashed_password = bcrypt.hashpw(
        password.encode('utf-8'),
        bcrypt.gensalt()
    )

    # Create new user
    new_user = User(
        username=username,
        email=email,
        password=hashed_password.decode('utf-8')
    )

    db.session.add(new_user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully"
    }), 201




@auth_bp.route('/login', methods=['POST'])
def login():

    data = request.get_json()

    email = data.get('email')
    password = data.get('password')

    # Find user
    user = User.query.filter_by(email=email).first()

    if not user:
        return jsonify({
            "message": "User not found"
        }), 404

    # Verify password
    if bcrypt.checkpw(
        password.encode('utf-8'),
        user.password.encode('utf-8')
    ):

        access_token = create_access_token(identity=str(user.id))

        return jsonify({
            "access_token": access_token
        }), 200

    return jsonify({
        "message": "Invalid password"
    }), 401



@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def profile():

    current_user_id = get_jwt_identity()

    user = User.query.get(current_user_id)

    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email
    }), 200