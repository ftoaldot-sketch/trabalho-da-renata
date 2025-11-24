let cart = JSON.parse(localStorage.getItem("cart")) || [];

const checkoutItems = document.getElementById("checkout-items");
const checkoutTotal = document.getElementById("checkout-total");

function renderCheckout() {
    if (cart.length === 0) {
        checkoutItems.innerHTML = "<p>Seu carrinho está vazio!</p>";
        return;
    }

    let total = 0;
    checkoutItems.innerHTML = "";

    cart.forEach(item => {
        total += item.price * item.quantity;
        checkoutItems.innerHTML += `
            <div class="checkout-item">
                <strong>${item.name}</strong> — Qtd: ${item.quantity}  
                <span style="float:right">R$ ${(item.price * item.quantity).toFixed(2)}</span>
            </div>
        `;
    });

    checkoutTotal.textContent = "R$ " + total.toFixed(2);
}

renderCheckout();

document.getElementById("finalizar").addEventListener("click", () => {
    alert("Compra concluída! (Simulação)");
    localStorage.removeItem("cart");
    window.location.href = "/";
});