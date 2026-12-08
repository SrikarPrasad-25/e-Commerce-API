# Mini E-commerce API

A backend REST API for a mini e-commerce system built using Flask, PostgreSQL, SQLAlchemy, and JWT Authentication.

## Features

- User registration
- User login
- Password hashing
- JWT authentication
- Protected routes
- Product CRUD operations
- Add products to cart
- View cart
- Remove cart items
- Place orders
- View order history
- PostgreSQL database integration

## Tech Stack

- Python
- Flask
- PostgreSQL
- SQLAlchemy
- Flask-JWT-Extended
- bcrypt
- PowerShell / REST API testing

## Project Structure

```text
ecommerce-api/
│
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── README.md
│
├── models/
│   ├── user.py
│   ├── product.py
│   ├── cart.py
│   └── order.py
│
├── routes/
│   ├── auth_routes.py
│   ├── product_routes.py
│   ├── cart_routes.py
│   └── order_routes.py
│
├── services/
│   ├── cart_service.py
│   └── order_service.py
│
└── utils/
    └── responses.py

---------------------------------------------------------------------------------------------------------------------------------------------------

# Example Requests

Register User-
Invoke-RestMethod -Uri "http://127.0.0.1:5000/register" `
-Method POST `
-Headers @{"Content-Type"="application/json"} `
-Body '{
    "username":"srikar",
    "email":"srikar@gmail.com",
    "password":"123456"
}'


Login User-
$response = Invoke-RestMethod -Uri "http://127.0.0.1:5000/login" `
-Method POST `
-Headers @{"Content-Type"="application/json"} `
-Body '{
    "email":"srikar@gmail.com",
    "password":"123456"
}'

$token = $response.access_token


Add Product-
Invoke-RestMethod -Uri "http://127.0.0.1:5000/products" `
-Method POST `
-Headers @{"Content-Type"="application/json"} `
-Body '{
    "name":"Laptop",
    "description":"Gaming Laptop",
    "price":75000,
    "stock":5
}'


Add to Cart-
Invoke-RestMethod -Uri "http://127.0.0.1:5000/cart" `
-Method POST `
-Headers @{
    "Content-Type"="application/json"
    Authorization="Bearer $token"
} `
-Body '{
    "product_id":1,
    "quantity":2
}'


Place Order-
Invoke-RestMethod -Uri "http://127.0.0.1:5000/orders" `
-Method POST `
-Headers @{
    Authorization="Bearer $token"
}

---------------------------------------------------------------------------------------------------------------------------------------------------

Setup Instructions
1. Clone the repository
git clone https://github.com/your-username/ecommerce-api.git
cd ecommerce-api
2. Create virtual environment
python -m venv venv
3. Activate virtual environment

For Windows:

venv\Scripts\activate
4. Install dependencies
pip install -r requirements.txt
5. Create PostgreSQL database
CREATE DATABASE ecommerce_db;
6. Update database URL

In config.py, update:

SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:your_password@localhost/ecommerce_db'
7. Run the project
python app.py

Server runs at:

http://127.0.0.1:5000