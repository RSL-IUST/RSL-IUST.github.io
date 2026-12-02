// Button for the 3D model figure (layouts/_shortcodes/model3d.html).
// The viewer and the model are downloaded on the first press. Without JavaScript the
// button stays hidden and the still image is an ordinary figure.
document.querySelectorAll("[data-model]").forEach((frame) => {
  const start = frame.querySelector(".model-start");
  const bar = frame.parentElement.querySelector(".model-bar");
  const status = frame.parentElement.querySelector(".model-status");
  const { model, viewer, label, loading, error } = frame.dataset;

  start.addEventListener("click", async () => {
    start.disabled = true;
    status.textContent = loading;
    try {
      const { show } = await import(viewer);
      const reset = await show(frame, model, label);
      start.remove();
      status.textContent = "";
      bar.hidden = false;
      bar.querySelector("button").addEventListener("click", reset);
      frame.querySelector("canvas").focus({ preventScroll: true });
    } catch (problem) {
      console.error(problem);
      status.textContent = error;
      start.disabled = false;
    }
  });
  start.hidden = false;
});
