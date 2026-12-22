/* Oferta comercial da home — independente do loader, GSAP, Lenis e proposta. */
const section = document.querySelector("[data-commercial-plans]");

if (section) {
  const conditions = {
    anual: { label: "Anual", note: "Compromisso de 12 meses · valores mensais", prices: { Basic: 3000, Pro: 5000, Plus: 7000 } },
    semestral: { label: "6 meses", note: "Compromisso de 6 meses · valores mensais", prices: { Basic: 3500, Pro: 5500, Plus: 7500 } },
    mensal: { label: "Sem fidelidade", note: "Sem compromisso de permanência · valores mensais", prices: { Basic: 4000, Pro: 6000, Plus: 8000 } },
  };
  const format = new Intl.NumberFormat("pt-BR", { maximumFractionDigits: 0 });
  const note = section.querySelector("[data-term-note]");
  const prices = section.querySelectorAll("[data-commercial-price]");
  const contacts = section.querySelectorAll("[data-commercial-contact]");

  function update(term) {
    const condition = conditions[term];
    if (!condition) return;
    note.textContent = condition.note;
    prices.forEach((price) => {
      price.textContent = format.format(condition.prices[price.dataset.commercialPrice]);
    });
    contacts.forEach((contact) => {
      const subject = encodeURIComponent(`Consultoria ${contact.dataset.commercialContact} — ${condition.label}`);
      contact.setAttribute("href", `mailto:admin@mochibrothers.com?subject=${subject}`);
    });
  }

  section.addEventListener("change", (event) => {
    if (event.target.matches('input[name="prazo-consultoria"]')) update(event.target.value);
  });
  update(section.querySelector('input[name="prazo-consultoria"]:checked')?.value || "anual");
}
