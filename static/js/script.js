const selects = document.querySelectorAll("select");

selects.forEach((select) => {
  select.addEventListener("change", () => {
    select.style.transform = "scale(1.02)";
    select.style.boxShadow = "0 0 24px rgba(34,211,238,.22)";

    setTimeout(() => {
      select.style.transform = "scale(1)";
      select.style.boxShadow = "none";
    }, 220);
  });
});