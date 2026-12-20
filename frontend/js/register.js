const registrationForm = document.getElementById("register-form");
const registrationMessage = document.getElementById("form-message");

registrationForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  registrationMessage.textContent = "";
  registrationMessage.className = "message-area";

  const student = Object.fromEntries(new FormData(registrationForm).entries());
  try {
    const response = await fetch("/api/students", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(student),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Registration failed.");
    registrationMessage.textContent = "Student registered successfully.";
    registrationMessage.classList.add("message", "message-success");
    registrationForm.reset();
  } catch (error) {
    registrationMessage.textContent = error.message || "Could not reach the server.";
    registrationMessage.classList.add("message", "message-error");
  }
});
