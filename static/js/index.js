// ===========================
// THEME SWITCH (FINAL)
// ===========================

const savedTheme = localStorage.getItem("theme") || "light";
document.documentElement.setAttribute("data-theme", savedTheme);

const themeToggleBtn = document.getElementById("theme-toggle");

if (themeToggleBtn) {
    themeToggleBtn.addEventListener("click", () => {
        const current = document.documentElement.getAttribute("data-theme");
        const next = current === "dark" ? "light" : "dark";
        document.documentElement.setAttribute("data-theme", next);
        localStorage.setItem("theme", next);

        // Alterando o ícone do botão também
        themeToggleBtn.textContent = next === "dark" ? "🌜" : "🌞";
    });
}
