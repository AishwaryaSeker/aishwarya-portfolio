document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("contactForm");
    const statusEl = document.getElementById("formStatus");
    const submitBtn = document.getElementById("submitBtn");
  
    if (!form) return;
  
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
  
      const payload = {
        name: document.getElementById("name").value.trim(),
        email: document.getElementById("email").value.trim(),
        subject: document.getElementById("subject").value.trim(),
        message: document.getElementById("message").value.trim(),
      };
  
      submitBtn.disabled = true;
      submitBtn.textContent = "Sending...";
      statusEl.textContent = "";
      statusEl.className = "form-status";
  
      try {
        const response = await fetch("/api/contact", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify(payload),
        });
  
        const result = await response.json();
  
        if (response.ok) {
          statusEl.textContent = result.message || "Message sent successfully!";
          statusEl.classList.add("success");
          form.reset();
        } else {
          statusEl.textContent = result.detail || "Something went wrong. Please try again.";
          statusEl.classList.add("error");
        }
      } catch (err) {
        statusEl.textContent = "Could not reach the FastAPI server. Make sure it is running.";
        statusEl.classList.add("error");
      } finally {
        submitBtn.disabled = false;
        submitBtn.innerHTML = "Send Message &rarr;";
      }
    });
  });