const statusMessage = document.getElementById('status');

for (const button of document.querySelectorAll('button[data-copy]')) {
  button.addEventListener('click', async () => {
    try {
      const response = await fetch(`./${button.dataset.copy}.md`);
      if (!response.ok) throw new Error('Markdown unavailable');
      await navigator.clipboard.writeText(await response.text());
      statusMessage.textContent = 'Markdown copied.';
    } catch {
      statusMessage.textContent = 'Copy was unavailable. Use the Download link instead.';
    }
  });
}
