const calculatorForm = document.getElementById("calculator-form");
const calculatorMessage = document.getElementById("calculator-message");
const resultValue = document.getElementById("result-value");
const resultCaption = document.getElementById("result-caption");

calculatorForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  calculatorMessage.textContent = "";
  calculatorMessage.className = "message-area";

  const requestBody = {
    a: Number(calculatorForm.elements.a.value),
    b: Number(calculatorForm.elements.b.value),
    operation: calculatorForm.elements.operation.value,
  };
  try {
    const response = await fetch("/api/calculate", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(requestBody),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Calculation failed.");
    resultValue.textContent = String(result.result);
    resultValue.classList.remove("result-placeholder");
    resultValue.classList.add("result-value");
    resultCaption.textContent = "Calculated successfully by the Flask server.";
  } catch (error) {
    calculatorMessage.textContent = error.message || "Could not reach the server.";
    calculatorMessage.classList.add("message", "message-error");
  }
});
