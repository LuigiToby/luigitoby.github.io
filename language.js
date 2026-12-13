const siteLanguage = {
  read() {
    try {
      const saved = localStorage.getItem('site-language');
      if (['en', 'es', 'fr'].includes(saved)) return saved;
    } catch {
      // The site can render its default language without storage.
    }
    return 'en';
  },
  save(language) {
    try {
      localStorage.setItem('site-language', language);
    } catch {
      // Language links still open their destination without storage.
    }
  },
};

const headerControls = document.querySelector('.site-header .header-controls');

if (headerControls) {
  let menu = headerControls.querySelector('.portfolio-language');
  if (!menu) {
    menu = document.createElement('nav');
    menu.className = 'portfolio-language';
    menu.setAttribute('aria-label', 'Language');

    const current = document.createElement('span');
    current.className = 'ctrl-btn';
    current.lang = document.documentElement.lang;
    current.textContent = current.lang.toUpperCase();
    current.setAttribute('aria-current', 'true');
    menu.append(current);
    headerControls.append(menu);
  }

  const languages = { en: 'English', es: 'Español', fr: 'Français' };
  for (const [lang, name] of Object.entries(languages)) {
    const available = menu.querySelector(`.ctrl-btn[lang="${lang}"]`);
    if (available) {
      menu.append(available);
      continue;
    }

    const option = document.createElement('span');
    option.className = 'language-option';

    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'ctrl-btn';
    button.lang = lang;
    button.textContent = lang.toUpperCase();
    button.setAttribute('aria-label', name);
    button.setAttribute('aria-disabled', 'true');
    button.setAttribute('aria-describedby', `language-note-${lang}`);

    const note = document.createElement('span');
    note.id = `language-note-${lang}`;
    note.className = 'language-note';
    note.lang = 'en';
    note.setAttribute('role', 'tooltip');
    note.textContent = 'Sorry, not yet implemented :c';

    option.addEventListener('pointerenter', () => delete option.dataset.dismissed);
    button.addEventListener('focus', () => delete option.dataset.dismissed);
    option.addEventListener('keydown', event => {
      if (event.key === 'Escape') option.dataset.dismissed = '';
    });

    option.append(button, note);
    menu.append(option);
  }
}

for (const control of document.querySelectorAll('[data-site-language]')) {
  control.addEventListener('click', () => siteLanguage.save(control.dataset.siteLanguage));
}

const projectsBack = document.querySelector('[data-projects-back]');
if (projectsBack) {
  const previous = document.referrer ? new URL(document.referrer) : null;
  const fromProjects = previous?.origin === location.origin && previous.pathname.startsWith('/projects/');
  const spanish = fromProjects ? previous.pathname.startsWith('/projects/es/') : siteLanguage.read() === 'es';
  if (spanish) {
    projectsBack.href = '/projects/es/';
    projectsBack.textContent = '← Proyectos';
  }
}

if (document.body.hasAttribute('data-site-copy')) {
  const labels = [...document.querySelectorAll('[data-es]')].map(node => [node, node.textContent]);
  const links = [...document.querySelectorAll('[data-es-href]')].map(node => [node, node.getAttribute('href')]);
  const buttons = document.querySelectorAll('[data-site-copy-language]');
  const navigation = document.querySelectorAll('.site-header [data-site-language]');

  function setCopy(lang) {
    document.documentElement.lang = lang;
    for (const [node, english] of labels) node.textContent = lang === 'es' ? node.dataset.es : english;
    for (const [node, english] of links) node.href = lang === 'es' ? node.dataset.esHref : english;
    for (const link of navigation) link.dataset.siteLanguage = lang;
    for (const button of buttons) {
      button.setAttribute('aria-pressed', String(button.dataset.siteCopyLanguage === lang));
    }
    document.getElementById('mode-toggle')?.setAttribute('aria-label', lang === 'es' ? 'Tema claro' : 'Light theme');
  }

  const requested = new URLSearchParams(location.search).get('lang') || siteLanguage.read();
  setCopy(requested === 'es' ? 'es' : 'en');
  for (const button of buttons) {
    button.hidden = false;
    button.addEventListener('click', () => {
      const lang = button.dataset.siteCopyLanguage;
      siteLanguage.save(lang);
      setCopy(lang);
      const url = new URL(location.href);
      url.searchParams.set('lang', lang);
      history.replaceState(null, '', url);
    });
  }
}
