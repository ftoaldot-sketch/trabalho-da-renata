document.addEventListener('DOMContentLoaded', function () {
    // Pega o tema salvo no localStorage ou usa "light" por padrão
    const savedTheme = localStorage.getItem("theme") || "light";  // "light" por padrão
    document.documentElement.setAttribute("data-theme", savedTheme);  // Aplica o tema salvo

    const themeToggleBtn = document.getElementById("theme-toggle");

    if (themeToggleBtn) {
        // Adiciona o evento de clique para alternar o tema
        themeToggleBtn.addEventListener("click", () => {
            const current = document.documentElement.getAttribute("data-theme");
            const next = current === "dark" ? "light" : "dark";  // Alterna entre "light" e "dark"
            document.documentElement.setAttribute("data-theme", next);  // Aplica o novo tema
            localStorage.setItem("theme", next);  // Salva a preferência de tema no localStorage

            // Altera o ícone do botão dependendo do tema
            themeToggleBtn.textContent = next === "dark" ? "🌜" : "🌞";
        });
    }
});
