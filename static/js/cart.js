// ========================================
// CARRINHO — Limpíssimo, Final
// ========================================

// Carregar carrinho
let cart = JSON.parse(localStorage.getItem("gamefreak_cart")) || [];

// ELEMENTOS
const openCartBtn = document.getElementById("open-cart");
const closeCartBtn = document.getElementById("close-cart");
const overlay = document.getElementById("overlay");
const cartSidebar = document.getElementById("cart-sidebar");
const cartItems = document.getElementById("cart-items");
const cartTotal = document.getElementById("cart-total");
const cartCount = document.getElementById("cart-count");

// ======================
// ABRIR / FECHAR
// ======================

function openCart() {
    cartSidebar.classList.add("open");
    overlay.classList.add("show");
    renderCart();
}

function closeCart() {
    cartSidebar.classList.remove("open");
    overlay.classList.remove("show");
}

openCartBtn?.addEventListener("click", openCart);
closeCartBtn?.addEventListener("click", closeCart);
overlay?.addEventListener("click", closeCart);

// ======================
// SALVAR
// ======================

function saveCart() {
    localStorage.setItem("gamefreak_cart", JSON.stringify(cart));
    cartCount.textContent = cart.reduce((a, b) => a + b.quantity, 0);
}

// ======================
// ADICIONAR
// ======================

function addToCart(product) {
    const exists = cart.find(i => i.id == product.id);

    if (exists) {
        exists.quantity++;
    } else {
        cart.push({ ...product, quantity: 1 });
    }

    saveCart();
    renderCart();
}

// ======================
// REMOVER
// ======================

function removeFromCart(id) {
    cart = cart.filter(i => i.id != id);
    saveCart();
    renderCart();
}

// ======================
// RENDERIZAR
// ======================

function renderCart() {

    if (cart.length === 0) {
        cartItems.innerHTML = `<p class="loading">Seu carrinho está vazio.</p>`;
        cartTotal.textContent = "R$ 0.00";
        cartCount.textContent = "0";
        return;
    }

    cartItems.innerHTML = "";
    let total = 0;

    cart.forEach(item => {
        const itemEl = document.createElement("div");
        itemEl.classList.add("cart-item");

        const subtotal = item.price * item.quantity;
        total += subtotal;

        itemEl.innerHTML = `
            <img src="${item.image}" alt="${item.name}">
            <div class="info">
                <strong>${item.name}</strong>
                <p>R$ ${item.price.toFixed(2)}</p>

                <div class="qty">
                    <button class="qty-minus">−</button>
                    <span>${item.quantity}</span>
                    <button class="qty-plus">+</button>
                </div>
            </div>
            <button class="remove-btn">✖</button>
        `;

        // Remover
        itemEl.querySelector(".remove-btn").addEventListener("click", () => {
            removeFromCart(item.id);
        });

        // + quantidade
        itemEl.querySelector(".qty-plus").addEventListener("click", () => {
            item.quantity++;
            saveCart();
            renderCart();
        });

        // - quantidade
        itemEl.querySelector(".qty-minus").addEventListener("click", () => {
            if (item.quantity > 1) item.quantity--;
            else removeFromCart(item.id);

            saveCart();
            renderCart();
        });

        cartItems.appendChild(itemEl);
    });

    cartTotal.textContent = "R$ " + total.toFixed(2);
}

// ======================
// BOTÕES "Adicionar"
// ======================

document.addEventListener("click", (e) => {
    if (e.target.classList.contains("add-to-cart")) {
        const card = e.target.closest("[data-id]");

        if (!card) return;

        const product = {
            id: card.dataset.id,
            name: card.querySelector("h2, .product-name, h4")?.textContent.trim(),
            price: parseFloat(
                card.querySelector(".product-price, p")
                    .textContent.replace("Preço: R$ ", "").replace("R$ ", "")
            ),
            image: card.querySelector("img")?.src
        };

        addToCart(product);

        e.target.classList.add("added");
        setTimeout(() => e.target.classList.remove("added"), 700);
    }
});

// Inicializar UI
saveCart();
renderCart();