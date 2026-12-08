const API_BASE = "http://127.0.0.1:5000";
let token = localStorage.getItem("token") || "";

window.onload = () => {
    updateLoginStatus();
    getProducts();
};

function showToast(message) {
    const toast = document.getElementById("toast");
    toast.innerText = message;
    toast.style.display = "block";

    setTimeout(() => {
        toast.style.display = "none";
    }, 3000);
}

function updateLoginStatus() {
    const status = document.getElementById("loginStatus");
    if (token) {
        status.innerText = "Logged in successfully";
        status.style.color = "#22c55e";
    } else {
        status.innerText = "Not logged in";
        status.style.color = "#facc15";
    }
}

async function apiRequest(endpoint, method = "GET", body = null, auth = false) {
    const headers = {
        "Content-Type": "application/json"
    };

    if (auth && token) {
        headers["Authorization"] = `Bearer ${token}`;
    }

    const options = {
        method,
        headers
    };

    if (body) {
        options.body = JSON.stringify(body);
    }

    const response = await fetch(`${API_BASE}${endpoint}`, options);
    const data = await response.json();

    if (!response.ok) {
        throw new Error(data.message || data.msg || "Something went wrong");
    }

    return data;
}

async function registerUser() {
    try {
        const data = await apiRequest("/register", "POST", {
            username: document.getElementById("regUsername").value,
            email: document.getElementById("regEmail").value,
            password: document.getElementById("regPassword").value
        });

        showToast(data.message || "Registered successfully");
    } catch (error) {
        showToast(error.message);
    }
}

async function loginUser() {
    try {
        const data = await apiRequest("/login", "POST", {
            email: document.getElementById("loginEmail").value,
            password: document.getElementById("loginPassword").value
        });

        token = data.access_token;
        localStorage.setItem("token", token);
        updateLoginStatus();
        showToast("Login successful");
    } catch (error) {
        showToast(error.message);
    }
}

async function addProduct() {
    try {
        const data = await apiRequest("/products", "POST", {
            name: document.getElementById("productName").value,
            description: document.getElementById("productDescription").value,
            price: Number(document.getElementById("productPrice").value),
            stock: Number(document.getElementById("productStock").value)
        });

        showToast(data.message || "Product added");
        getProducts();
    } catch (error) {
        showToast(error.message);
    }
}

async function getProducts() {
    try {
        const products = await apiRequest("/products");

        const box = document.getElementById("products");
        box.innerHTML = "";

        if (!products.length) {
            box.innerHTML = "<p>No products available</p>";
            return;
        }

        products.forEach(product => {
            box.innerHTML += `
                <div class="item">
                    <h3>${product.name}</h3>
                    <p>${product.description || "No description"}</p>
                    <p class="price">₹${product.price}</p>
                    <p>Stock: ${product.stock}</p>
                    <button onclick="addToCart(${product.id})">Add to Cart</button>
                </div>
            `;
        });
    } catch (error) {
        showToast(error.message);
    }
}

async function addToCart(productId) {
    if (!token) {
        showToast("Please login first");
        return;
    }

    try {
        const data = await apiRequest("/cart", "POST", {
            product_id: productId,
            quantity: 1
        }, true);

        showToast(data.message || "Added to cart");
    } catch (error) {
        showToast(error.message);
    }
}

async function viewCart() {
    if (!token) {
        showToast("Please login first");
        return;
    }

    try {
        const cart = await apiRequest("/cart", "GET", null, true);

        const box = document.getElementById("cart");
        box.innerHTML = "";

        if (!cart.length) {
            box.innerHTML = "<p>Your cart is empty</p>";
            return;
        }

        cart.forEach(item => {
            box.innerHTML += `
                <div class="item">
                    <h3>${item.product_name}</h3>
                    <p class="price">₹${item.price}</p>
                    <p>Quantity: ${item.quantity}</p>
                    <button onclick="removeCartItem(${item.cart_item_id})">Remove</button>
                </div>
            `;
        });
    } catch (error) {
        showToast(error.message);
    }
}

async function removeCartItem(cartItemId) {
    try {
        const data = await apiRequest(`/cart/${cartItemId}`, "DELETE", null, true);
        showToast(data.message || "Removed from cart");
        viewCart();
    } catch (error) {
        showToast(error.message);
    }
}

async function placeOrder() {
    if (!token) {
        showToast("Please login first");
        return;
    }

    try {
        const data = await apiRequest("/orders", "POST", null, true);
        showToast(data.message || "Order placed");
        viewCart();
    } catch (error) {
        showToast(error.message);
    }
}

async function viewOrders() {
    if (!token) {
        showToast("Please login first");
        return;
    }

    try {
        const orders = await apiRequest("/orders", "GET", null, true);

        const box = document.getElementById("orders");
        box.innerHTML = "";

        if (!orders.length) {
            box.innerHTML = "<p>No orders found</p>";
            return;
        }

        orders.forEach(order => {
            let itemsHTML = "";

            if (order.items) {
                order.items.forEach(item => {
                    itemsHTML += `<p>${item.product_name} × ${item.quantity} = ₹${item.price}</p>`;
                });
            }

            box.innerHTML += `
                <div class="item">
                    <h3>Order ID: ${order.order_id}</h3>
                    <p class="price">₹${order.total_price}</p>
                    ${itemsHTML}
                </div>
            `;
        });
    } catch (error) {
        showToast(error.message);
    }
}