(() => {
  'use strict';
  const root = document.documentElement;

  function remember(key, value) {
    try { localStorage.setItem(key, value); } catch {}
  }

  const menu = document.querySelector('.menu');
  if (menu) {
    const header = menu.closest('header');
    menu.hidden = false;
    function setMenu(open) {
      menu.setAttribute('aria-expanded', String(open));
      header.classList.toggle('expanded', open);
    }
    menu.addEventListener('click', () => setMenu(!header.classList.contains('expanded')));
    document.addEventListener('click', (event) => {
      if (!menu.contains(event.target)) setMenu(false);
    });
    header.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && header.classList.contains('expanded')) {
        setMenu(false);
        menu.focus();
      }
    });
    header.addEventListener('focusout', (event) => {
      if (!header.contains(event.relatedTarget)) setMenu(false);
    });
  }

  const theme = document.querySelector('#theme');
  if (theme) {
    theme.value = root.dataset.theme || 'auto';
    theme.parentElement.hidden = false;
    theme.addEventListener('change', () => {
      if (theme.value === 'auto') delete root.dataset.theme;
      else root.dataset.theme = theme.value;
      remember('pqTheme', theme.value);
    });
  }

  document.querySelectorAll('a[data-lang]').forEach((link) => {
    link.addEventListener('click', () => {
      link.hash = location.hash;
      remember('pqLang', link.dataset.lang);
    });
  });

  const copy = document.querySelector('[data-copy]');
  if (copy && navigator.clipboard?.writeText) {
    const source = copy.closest('details').querySelector('code');
    const status = copy.parentElement.querySelector('[role="status"]');
    copy.hidden = false;
    copy.addEventListener('click', async () => {
      status.textContent = '';
      try {
        await navigator.clipboard.writeText(source.textContent);
        status.textContent = copy.dataset.success;
      } catch {
        status.textContent = copy.dataset.error;
      }
    });
  }

  const viewer = document.querySelector('#shot-viewer');
  if (viewer?.showModal) {
    const shots = [...document.querySelectorAll('.shot')];
    const image = viewer.querySelector('img');
    const title = viewer.querySelector('strong');
    const description = viewer.querySelector('figcaption span');
    let index = 0;
    let opener;

    function showShot(position) {
      index = (position + shots.length) % shots.length;
      const shot = shots[index];
      image.src = shot.href;
      image.alt = shot.querySelector('img').alt;
      viewer.querySelector('.position').textContent = `${index + 1} / ${shots.length}`;
      title.textContent = shot.querySelector('.shot-title').textContent;
      description.textContent = shot.closest('figure').querySelector('figcaption').textContent;
    }

    shots.forEach((shot, position) => {
      shot.setAttribute('aria-haspopup', 'dialog');
      shot.addEventListener('click', (event) => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
        event.preventDefault();
        opener = shot;
        showShot(position);
        viewer.showModal();
      });
    });

    viewer.querySelector('[data-previous]').addEventListener('click', () => showShot(index - 1));
    viewer.querySelector('[data-next]').addEventListener('click', () => showShot(index + 1));
    viewer.addEventListener('keydown', (event) => {
      if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
      event.preventDefault();
      showShot(index + (event.key === 'ArrowRight' ? 1 : -1));
    });
    viewer.addEventListener('close', () => opener?.focus());
  }

  const latest = document.querySelector('[data-latest]');
  if (latest) {
    fetch('https://api.github.com/repos/party-queue/party-queue/releases/latest', {
      headers: { Accept: 'application/vnd.github+json' },
    })
      .then((response) => {
        if (!response.ok) throw new Error('Release lookup failed');
        return response.json();
      })
      .then((release) => {
        const apk = release.assets?.find((asset) => asset.name === 'party-queue.apk');
        const date = new Date(release.published_at);
        if (!release.tag_name || !Number.isFinite(date.getTime())) return;
        const size = apk?.size;
        const template = size > 0 ? latest.dataset.latest : latest.dataset.latestNoSize;
        latest.textContent = template
          .replace('{v}', release.tag_name.replace(/^v/, ''))
          .replace('{date}', date.toLocaleDateString(root.lang === 'pl' ? 'pl-PL' : 'en-GB', { dateStyle: 'long', timeZone: 'UTC' }))
          .replace('{mb}', Math.round(size / 1048576));
      })
      .catch(() => {});
  }

  // hero video cinema mode (like YouTube theater): click the video or its
  // expand button to stretch it across the page while the rest dims;
  // click again, press the button, Esc, or click outside the video to exit
  const heroVideo = document.querySelector('.hero-video video');
  if (heroVideo) {
    const heroSection = document.querySelector('.hero');
    const expandButton = document.querySelector('.video-expand');

    function setCinema(on) {
      document.body.classList.toggle('cinema', on);
      heroVideo.controls = on;
      if (expandButton) {
        expandButton.setAttribute('aria-pressed', String(on));
        const label = on ? expandButton.dataset.closeLabel : expandButton.dataset.expandLabel;
        if (label) {
          expandButton.setAttribute('aria-label', label);
          expandButton.title = label;
        }
      }
    }

    function toggleCinema() {
      setCinema(!document.body.classList.contains('cinema'));
    }

    expandButton?.addEventListener('click', toggleCinema);
    // in cinema mode the video has controls, so only expand on click while small
    heroVideo.addEventListener('click', () => {
      if (!document.body.classList.contains('cinema')) toggleCinema();
    });
    heroSection?.addEventListener('click', (event) => {
      if (document.body.classList.contains('cinema') && !event.target.closest('.hero-video')) {
        setCinema(false);
      }
    });
    document.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && document.body.classList.contains('cinema')) {
        setCinema(false);
        expandButton?.focus();
      }
    });
  }

  // respect reduced-motion: leave the poster frame instead of autoplaying the hero video
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.querySelectorAll('video[autoplay]').forEach((v) => v.pause());
  }
})();
