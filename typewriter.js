(() => {
  const display = document.getElementById('typewriter');
  const fullName = display.textContent;
  const characters = Array.from(fullName);
  const typedText = document.createTextNode('');
  const cursor = document.createElement('span');
  cursor.className = 'cursor';

  display.parentElement.setAttribute('aria-label', fullName);
  display.setAttribute('aria-hidden', 'true');

  let nextFrame;
  let timer;

  function play() {
    cancelAnimationFrame(nextFrame);
    clearTimeout(timer);

    // Start on a visible frame, independently of the bio and its Markdown parser.
    nextFrame = requestAnimationFrame(() => {
      let index = 0;
      typedText.data = '';
      display.replaceChildren(typedText, cursor);

      function typeNext() {
        typedText.appendData(characters[index]);
        index++;
        timer = index < characters.length
          ? setTimeout(typeNext, 65)
          : setTimeout(() => cursor.remove(), 900);
      }

      typeNext();
    });
  }

  play();
  window.addEventListener('pageshow', event => {
    if (event.persisted) play();
  });
})();
