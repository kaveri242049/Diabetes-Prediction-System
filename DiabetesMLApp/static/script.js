document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("predictionForm");

  if (form) {
    form.addEventListener("submit", (e) => {
      const inputs = form.querySelectorAll("input");
      let valid = true;

      inputs.forEach(input => {
        if (input.value.trim() === "") {
          input.style.border = "2px solid red";
          valid = false;
        } else {
          input.style.border = "1px solid #ccc";
        }
      });

      if (!valid) {
        e.preventDefault();
        alert("⚠️ Please fill all fields before submitting!");
      }
    });
  }
});
