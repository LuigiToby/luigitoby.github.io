(() => {
  const previews = new Map();

  function readPreview(pageUrl) {
    if (!previews.has(pageUrl)) {
      previews.set(pageUrl, fetch(pageUrl)
        .then(async response => {
          if (!response.ok) return null;
          const page = new DOMParser().parseFromString(await response.text(), 'text/html');
          const image = page.querySelector('meta[property="og:image"]')?.content;
          if (!image) return null;
          const url = new URL(image, response.url);
          return ['https:', 'http:'].includes(url.protocol) ? url.href : null;
        })
        .catch(() => null));
    }
    return previews.get(pageUrl);
  }

  async function update(link, image) {
    const pageUrl = link.href;
    if (image.dataset.page === pageUrl) return;
    image.dataset.page = pageUrl;
    image.hidden = true;
    image.removeAttribute('src');

    const url = await readPreview(pageUrl);
    if (!url || image.dataset.page !== pageUrl) return;
    image.onload = () => { image.hidden = false; };
    image.onerror = () => { image.hidden = true; };
    image.src = url;
  }

  window.siteSharePreviews = { update };

  for (const link of document.querySelectorAll('.item-list-with-previews > .item-entry')) {
    const image = document.createElement('img');
    image.className = 'item-preview';
    image.alt = '';
    image.width = 320;
    image.height = 168;
    image.decoding = 'async';
    image.hidden = true;
    link.append(image);
    update(link, image);
  }
})();
