
const API_URL = "http://127.0.0.1:8000/cart";

// GET API
async function loadCart() {
    try {
        const response = await fetch(API_URL);

        if (!response.ok) {
            throw new Error("Cart loading failed");
        }

        const data = await response.json();
        const cartContainer = document.getElementById("cart");

        cartContainer.replaceChildren();

        let total = 0;

        if (data.cart.length === 0) {
            cartContainer.textContent = "Cart is empty";
        }

        data.cart.forEach(product => {

            total += product.product_price;

            const item = document.createElement("div");
            item.className = "cart-item";

            const name = document.createElement("strong");
            name.textContent = product.product_name;

            const price = document.createElement("span");
            price.textContent =
                "₹" + product.product_price.toLocaleString("en-IN");

            const button = document.createElement("button");
            button.className = "remove-btn";
            button.textContent = "Remove";

            button.onclick = () => removeFromCart(product.product_name);

            item.append(name, price, button);
            cartContainer.appendChild(item);
        });

        document.getElementById("total-items").textContent =
            data.cart.length;

        document.getElementById("total-price").textContent =
            "₹" + total.toLocaleString("en-IN");

    } catch (error) {
        console.error(error);
        alert("Cart loading failed");
    }
}


// POST API
async function addToCart(name, price) {
    try {
        const response = await fetch(API_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                product_name: name,
                product_price: price
            })
        });

        if (response.ok) {
            await loadCart();
        } else {
            alert("Product add nahi hua");
        }

    } catch (error) {
        console.error(error);
        alert("Backend connection failed");
    }
}


// DELETE API
async function removeFromCart(name) {
    try {
        const response = await fetch(
            `${API_URL}/${encodeURIComponent(name)}`,
            {
                method: "DELETE"
            }
        );

        if (response.ok) {
            await loadCart();
        } else {
            alert("Product remove nahi hua");
        }

    } catch (error) {
        console.error(error);
        alert("Backend connection failed");
    }
}

loadCart();
