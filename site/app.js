const enquiryDialog = document.querySelector(".enquiry-dialog");
const modelSelect = document.querySelector("#model-select");

document.querySelectorAll(".enquire-button").forEach((button) => {
  button.addEventListener("click", () => {
    modelSelect.value = button.dataset.model;
    enquiryDialog.showModal();
  });
});

document.querySelector("#enquiry-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const form = event.currentTarget;
  const formData = new FormData(form);
  const subject = encodeURIComponent(`Future Ride ${formData.get("model")} enquiry`);
  const body = encodeURIComponent(
    `Hello Future Ride,\n\nI'm interested in ${formData.get("model")} .\n\nName: ${formData.get("name")}\nEmail: ${formData.get("email")}`
  );
  window.location.href = `mailto:${form.dataset.salesEmail}?subject=${subject}&body=${body}`;
  enquiryDialog.close();
});

const menuToggle = document.querySelector(".menu-toggle");
const mainNav = document.querySelector(".main-nav");
menuToggle.addEventListener("click", () => {
  const isOpen = menuToggle.getAttribute("aria-expanded") === "true";
  menuToggle.setAttribute("aria-expanded", String(!isOpen));
  menuToggle.setAttribute("aria-label", isOpen ? "Open navigation" : "Close navigation");
  mainNav.classList.toggle("is-open", !isOpen);
});

mainNav.querySelectorAll("a").forEach((link) => {
  link.addEventListener("click", () => {
    menuToggle.setAttribute("aria-expanded", "false");
    menuToggle.setAttribute("aria-label", "Open navigation");
    mainNav.classList.remove("is-open");
  });
});

document.querySelector("#year").textContent = new Date().getFullYear();