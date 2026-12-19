document.addEventListener("DOMContentLoaded", function () {
  // Client-side checks supplement Django's server-side form validation.
  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    form.addEventListener("submit", function (event) {
      const requiredFields = form.querySelectorAll("input[required], textarea[required], select[required]");
      let firstInvalid = null;
      requiredFields.forEach(function (field) {
        field.setCustomValidity("");
        if (!field.value.trim()) {
          field.setCustomValidity("Please complete this field.");
          if (!firstInvalid) firstInvalid = field;
        }
      });
      const email = form.querySelector('input[type="email"]');
      if (email && email.value && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) {
        email.setCustomValidity("Please enter a valid email address.");
        firstInvalid = firstInvalid || email;
      }
      const imageInput = form.querySelector('input[type="file"]');
      if (imageInput && imageInput.files.length) {
        const file = imageInput.files[0];
        const allowed = ["image/jpeg", "image/png", "image/webp"];
        if (!allowed.includes(file.type)) {
          imageInput.setCustomValidity("Choose a JPG, PNG or WEBP image.");
          firstInvalid = firstInvalid || imageInput;
        } else if (file.size > 2 * 1024 * 1024) {
          imageInput.setCustomValidity("Image must be 2 MB or smaller.");
          firstInvalid = firstInvalid || imageInput;
        }
      }
      if (firstInvalid) {
        event.preventDefault();
        firstInvalid.reportValidity();
      }
    });
    form.querySelectorAll("input, textarea, select").forEach(function (field) {
      field.addEventListener("input", function () { field.setCustomValidity(""); });
      field.addEventListener("change", function () { field.setCustomValidity(""); });
    });
  });
});
