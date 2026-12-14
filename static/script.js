
document.addEventListener("DOMContentLoaded", () => {
    const buttons = document.querySelectorAll(".filter");
    const pizzas = document.querySelectorAll(".pizza-card");

    buttons.forEach(button => {
        button.addEventListener("click", () => {
            const category = button.dataset.category;

            buttons.forEach(item => {
                item.classList.remove("active");
            });

            button.classList.add("active");

            pizzas.forEach(pizza => {
                const matches =
                    category === "All" ||
                    pizza.dataset.category === category;

                pizza.classList.toggle("hidden", !matches);
            });
        });
    });
});
