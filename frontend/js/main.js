async function updateStudentCount() {
  const count = document.getElementById("student-count");
  if (!count) return;
  try {
    const response = await fetch("/api/students");
    if (!response.ok) throw new Error("Could not load student count.");
    count.textContent = String((await response.json()).length);
  } catch (error) {
    count.textContent = "Unavailable";
    count.title = error.message || "Could not load student count.";
  }
}

updateStudentCount();
