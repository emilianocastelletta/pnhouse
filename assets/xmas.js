/* PN HOUSE - Christmas 2026 */
/* Nevicata animata */

document.addEventListener("DOMContentLoaded", () => {

    const hero = document.querySelector(".hero");

    if (!hero) return;

    // Contenitore della neve
    const snow = document.createElement("div");
    snow.className = "xmas-snow";
    snow.setAttribute("aria-hidden", "true");

    hero.appendChild(snow);

    // Luci natalizie
    const lights = document.createElement("div");
    lights.className = "xmas-lights";
    lights.setAttribute("aria-hidden", "true");

    hero.appendChild(lights);

    // Rispetta le preferenze di accessibilità
    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    );

    if (reducedMotion.matches) return;

    // Generazione fiocchi
    const numberOfFlakes = 35;

    for (let i = 0; i < numberOfFlakes; i++) {

        const flake = document.createElement("span");

        flake.className = "xmas-snowflake";
        flake.textContent = "❄";

        // Posizione orizzontale casuale
        flake.style.left = Math.random() * 100 + "%";

        // Dimensione variabile
        flake.style.fontSize =
            (8 + Math.random() * 13) + "px";

        // Velocità variabile
        flake.style.animationDuration =
            (9 + Math.random() * 10) + "s";

        // Partenza distribuita nel tempo
        flake.style.animationDelay =
            (-Math.random() * 20) + "s";

        // Trasparenza variabile
        flake.style.opacity =
            0.3 + Math.random() * 0.6;

        snow.appendChild(flake);
    }

});
