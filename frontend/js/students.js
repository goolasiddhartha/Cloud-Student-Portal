const rows = document.getElementById("student-rows");
const recordCount = document.getElementById("record-count");
const emptyState = document.getElementById("empty-state");
const recordsMessage = document.getElementById("records-message");

function addCell(row, value) {
  const cell = document.createElement("td");
  cell.textContent = value;
  row.appendChild(cell);
}

async function loadStudents() {
  try {
    const response = await fetch("/api/students");
    const students = await response.json();
    if (!response.ok) throw new Error(students.error || "Could not load records.");
    recordCount.textContent = `${students.length} record${students.length === 1 ? "" : "s"}`;
    emptyState.hidden = students.length !== 0;
    students.forEach((student) => {
      const row = document.createElement("tr");
      addCell(row, student.id);
      addCell(row, student.name);
      addCell(row, student.reg_no);
      addCell(row, student.email);
      addCell(row, student.course);
      rows.appendChild(row);
    });
  } catch (error) {
    recordCount.textContent = "Records unavailable";
    recordsMessage.textContent = error.message || "Could not reach the server.";
    recordsMessage.classList.add("message", "message-error");
  }
}

loadStudents();
