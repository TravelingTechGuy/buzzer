const initBuzzerApp = () => {
  const button = document.getElementById('playBtn');
  const notesInput = document.getElementById('notes');
  const durationInput = document.getElementById('duration');

  button.addEventListener('click', async () => {
    const url = `/play?notes=${encodeURIComponent(notesInput.value)}&duration=${durationInput.value}`;

    // UI Feedback
    const originalText = button.textContent;
    button.disabled = true;
    button.textContent = 'Playing...';

    try {
      const response = await fetch(url, { method: 'GET' });
      const data = await response.json();
      console.log('Success:', data);
    } catch (error) {
      console.error('Request failed:', error);
    } finally {
      button.disabled = false;
      button.textContent = originalText;
    }
  });

  // Fetch available notes from Python on load
  const loadAvailableNotes = async () => {
    try {
      const response = await fetch('/notes');
      const notes = await response.json();
      const tableBody = document.getElementById('notesTableBody');

      if (tableBody) {
        tableBody.innerHTML = Object.entries(notes)
          .map(([note, freq]) => `<tr><td>${note}</td><td>${freq} Hz</td></tr>`)
          .join('');
      }
    } catch (error) {
      console.error('Error loading notes:', error);
    }
  };

  loadAvailableNotes();
};

document.addEventListener('DOMContentLoaded', initBuzzerApp);
