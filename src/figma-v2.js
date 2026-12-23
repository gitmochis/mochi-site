/* Interações Figma V2: o GSAP/Lenis existente fica intacto. */
const accordion = document.querySelector("[data-consultoria-accordion]");
if (accordion) {
  const items = [...accordion.querySelectorAll(".commerce__service")];
  const supportsHover = matchMedia("(hover: hover) and (pointer: fine)");
  const setOpen = (target) => {
    items.forEach((item, index) => {
      const active = index === target;
      item.classList.toggle("is-open", active);
      const button = item.querySelector(".commerce__service-toggle");
      const panel = item.querySelector(".commerce__service-panel");
      button.setAttribute("aria-expanded", String(active));
      panel.setAttribute("aria-hidden", String(!active));
      panel.toggleAttribute("inert", !active);
    });
    if (window.ScrollTrigger?.refresh) window.ScrollTrigger.refresh();
  };
  items.forEach((item, index) => {
    const button = item.querySelector(".commerce__service-toggle");
    button.addEventListener("pointerenter", () => { if (supportsHover.matches) setOpen(index); });
    item.addEventListener("pointerleave", () => {
      if (supportsHover.matches && !item.contains(document.activeElement)) setOpen(-1);
    });
    button.addEventListener("focus", () => setOpen(index));
    button.addEventListener("click", () => {
      if (!supportsHover.matches) setOpen(item.classList.contains("is-open") ? -1 : index);
      else setOpen(index);
    });
    item.addEventListener("focusout", (event) => {
      if (supportsHover.matches && !item.contains(event.relatedTarget) && !item.matches(":hover")) setOpen(-1);
    });
  });
  setOpen(-1);
}
