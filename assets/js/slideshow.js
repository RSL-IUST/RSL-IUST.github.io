// Buttons and counter for the home page slideshow
// (layouts/_partials/slideshow.html). Positions are measured from the first slide,
// so the same code works right-to-left.
document.querySelectorAll("[data-slides]").forEach((root) => {
  const track = root.querySelector(".slides-track");
  const nav = root.querySelector(".slides-nav");
  const count = root.querySelector(".slides-count");
  const slides = [...track.children];
  const total = slides.length;
  const format = new Intl.NumberFormat(document.documentElement.lang).format;

  const current = () =>
    Math.min(total - 1, Math.round(Math.abs(track.scrollLeft) / (track.clientWidth || 1)));

  const update = () => {
    const text = `${format(current() + 1)} / ${format(total)}`;
    if (count.textContent !== text) count.textContent = text;
  };

  nav.addEventListener("click", (event) => {
    const button = event.target.closest("[data-step]");
    if (!button) return;
    const next = (current() + Number(button.dataset.step) + total) % total;
    track.scrollTo({ left: slides[next].offsetLeft - slides[0].offsetLeft, behavior: "instant" });
    update(); // Do not wait for the scroll event, which can arrive late.
  });

  track.addEventListener("scroll", update, { passive: true });

  update();
  nav.hidden = false;
});
