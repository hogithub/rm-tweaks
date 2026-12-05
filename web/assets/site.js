// rm-tweaks: copy buttons, table labels for phones, and .qmd file loading.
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
