const apiForm = document.getElementById("api-form");
const endpointSelect = document.getElementById("endpoint");
const requestBody = document.getElementById("request-body");
const responseStatus = document.getElementById("response-status");
const responseBody = document.getElementById("response-body");
const responseMessage = document.getElementById("response-message");

const requestExamples = {
  "/api/students|GET": "",
  "/api/students|POST": JSON.stringify({
    name: "Demo Student",
    reg_no: "DEMO001",
    email: "demo@example.com",
    course: "AIML",
  }, null, 2),
  "/api/calculate|POST": JSON.stringify({
    a: 12,
    b: 4,
    operation: "multiply",
  }, null, 2),
  "/health|GET": "",
};

endpointSelect.addEventListener("change", () => {
  requestBody.value = requestExamples[endpointSelect.value];
  responseMessage.textContent = "";
  responseMessage.className = "message-area";
});

apiForm.addEventListener("submit", async (event) => {
  event.preventDefault();
  const [url, method] = endpointSelect.value.split("|");
  const options = { method, headers: { Accept: "application/json" } };
  responseMessage.textContent = "";
  responseMessage.className = "message-area";

  if (method === "POST") {
    try {
      options.headers["Content-Type"] = "application/json";
      options.body = JSON.stringify(JSON.parse(requestBody.value));
    } catch (_error) {
      responseStatus.textContent = "Invalid JSON";
      responseStatus.className = "response-status status-error";
      responseBody.textContent = JSON.stringify({ error: "Request body must be valid JSON." }, null, 2);
      return;
    }
  }

  try {
    const response = await fetch(url, options);
    const text = await response.text();
    let responseData;
    try {
      responseData = JSON.parse(text);
    } catch (_error) {
      responseData = { response: text };
    }
    responseStatus.textContent = `${response.status} ${response.statusText}`;
    responseStatus.className = `response-status ${response.ok ? "status-success" : "status-error"}`;
    responseBody.textContent = JSON.stringify(responseData, null, 2);
  } catch (error) {
    responseStatus.textContent = "Network error";
    responseStatus.className = "response-status status-error";
    responseBody.textContent = JSON.stringify({ error: error.message || "Could not reach the server." }, null, 2);
  }
});

requestBody.value = requestExamples[endpointSelect.value];
