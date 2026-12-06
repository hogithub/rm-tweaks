// rm-tweaks: copy buttons, table labels for phones, .qmd file loading, and the
// light/dark button.
{
  const ja = document.documentElement.lang === 'ja';
  const T = ja
    ? { copy: 'コピー', copied: 'コピー済み', selected: '選択済み', fail: 'ファイルを読み込めませんでした。上の「ファイルをダウンロード」から取得してください。' }
    : { copy: 'Copy', copied: 'Copied', selected: 'Selected', fail: 'Could not load the file. Use the download link above instead.' };

  // Label table cells so the stacked phone layout can show column names.
  for (const c of document.querySelectorAll('.stack td')) {
    let i = 0, p = c;
    while ((p = p.previousElementSibling)) i += p.colSpan;
    c.dataset.l = c.closest('table').rows[0].cells[i]?.textContent || '';
  }

  // Fill <pre data-qmd-src="..."> with the file, or with a paste-ready heredoc.
  const heredoc = (text, dir, name) =>
    `mkdir -p ${dir}\ncat > ${dir}/${name} <<'EOF'\n${text}\nEOF\nls ${dir}`;
  for (const el of document.querySelectorAll('pre[data-qmd-src]')) {
    const src = el.dataset.qmdSrc;
    fetch(src)
      .then(r => { if (!r.ok) throw new Error(r.status); return r.text(); })
      .then(raw => {
        // Spaces, not tabs: a tab pasted into an interactive shell triggers completion.
        const text = raw.replace(/\t/g, '    ').replace(/\s+$/, '');
        el.textContent = el.dataset.mode === 'heredoc'
          ? heredoc(text, el.dataset.dir, src.split('/').pop())
          : text;
      })
      .catch(() => { el.textContent = T.fail; });
  }

  // Remember the language a visitor picks with the "English" / "日本語" links.
  // The entry page (/) uses it before the browser language (see web/index.html).
  for (const a of document.querySelectorAll('a[lang="ja"], a[lang="en"]')) {
    a.addEventListener('click', () => {
      try { localStorage.setItem('rm-tweaks-lang', a.getAttribute('lang')); } catch (e) {}
    });
  }

  // Light/dark button at the right end of the top bar. Until it is pressed the
  // page follows the device setting; a press saves the choice (key read by the
  // <head> script that tools/build.py adds to every page, before drawing).
  const nav = document.querySelector('.bar nav');
  if (nav) {
    const root = document.documentElement;
    const media = matchMedia('(prefers-color-scheme: dark)');
    const isDark = () => (root.dataset.theme || (media.matches ? 'dark' : 'light')) === 'dark';
    const sun = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>';
    const moon = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>';
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'theme';
    const show = () => {
      const dark = isDark();
      // The icon shows the mode a press switches to.
      b.innerHTML = dark ? sun : moon;
      b.setAttribute('aria-label', dark
        ? (ja ? 'ライト表示にする' : 'Switch to light mode')
        : (ja ? 'ダーク表示にする' : 'Switch to dark mode'));
      b.title = b.getAttribute('aria-label');
    };
    b.addEventListener('click', () => {
      const next = isDark() ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('rm-tweaks-theme', next); } catch (e) {}
      show();
    });
    media.addEventListener('change', show);
    show();
    // A child of the bar, not of the nav, so on phones it can stay at the top
    // right next to the logo while the links wrap below (see style.css).
    nav.after(b);
  }

  // Copy buttons on every command block.
  for (const box of document.querySelectorAll('.cmd')) {
    const pre = box.querySelector('pre');
    const b = document.createElement('button');
    b.className = 'copy'; b.type = 'button'; b.textContent = T.copy;
    b.addEventListener('click', async () => {
      try { await navigator.clipboard.writeText(pre.textContent); b.textContent = T.copied; }
      catch (e) {
        const r = document.createRange(); r.selectNodeContents(pre);
        const s = getSelection(); s.removeAllRanges(); s.addRange(r); b.textContent = T.selected;
      }
      setTimeout(() => { b.textContent = T.copy; }, 1600);
    });
    box.appendChild(b);
  }
}
