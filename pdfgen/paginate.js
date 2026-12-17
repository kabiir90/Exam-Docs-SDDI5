/* Flow pagination for Doc(flow=True).
   The fixed pages (cover, contents, index) are already in #book. Every content panel is an <article> in #src.
   Panels follow each other on the same A5 page; long tables / lists / boxes continue on the next page.
   Then page numbers are written into the contents, the page links and the footers, and pages are paired into A4 sheets. */
document.fonts.ready.then(function () {   // measure with the real fonts
  const CFG = JSON.parse(document.getElementById('cfg').textContent);
  const book = document.getElementById('book');
  const startOf = {};          // panel code -> page number where it starts
  const over = [];             // panels that do not fit even on an empty page
  let n = book.children.length; // pages already in the book
  let inn = null, cur = null;

  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const fits = () => {            // content ends at least 2 px above the bottom of the page area
    if (inn.scrollHeight > inn.clientHeight + 0.5) return false;
    const last = inn.lastElementChild; if (!last) return true;
    const end = last.getBoundingClientRect().bottom + (parseFloat(getComputedStyle(last).marginBottom) || 0);
    return end <= inn.getBoundingClientRect().bottom - 2;
  };
  const empty = () => !inn.firstElementChild;
  const meaningful = node => node.nodeType === 1 || (node.nodeType === 3 && node.textContent.trim());

  function newPage(code, title, group, cont) {
    n += 1;
    const p = el('div', 'p');
    p.dataset.code = code;
    const t = el('div', 'ptitle', `<small>${group}</small>${title}${cont ? ' <span class="cont">(suite)</span>' : ''}`);
    inn = el('div', 'in');
    p.append(t, el('div', 'tab', code), inn, el('div', 'foot', `<span>${CFG.footer}</span><b>${n}</b>`));
    book.append(p);
    return p;
  }

  function splittable(e) {
    if (e.nodeType !== 1 || !/^(TABLE|UL|OL|DIV|SECTION)$/.test(e.tagName)) return false;
    if (e.matches('.ph, .nosplit, .flow, .chain, .mq, .key') || e.querySelector('svg')) return false;
    if (e.tagName === 'TABLE' && [...e.querySelectorAll('td,th')].some(c => c.rowSpan > 1)) return false;
    return true;
  }

  /* Put as much of e as fits into container (on the current page).
     Returns 0 = all placed, 1 = part placed (e keeps the rest), 2 = nothing placed (container unchanged). */
  function fill(container, e) {
    container.append(e);
    if (fits()) return 0;
    if (!splittable(e) || /flex|grid/.test(getComputedStyle(e).display)) { e.remove(); return 2; }
    e.remove();

    const shell = e.cloneNode(false);
    shell.removeAttribute('id');
    container.append(shell);
    let target = shell, items;
    const isTable = e.tagName === 'TABLE';
    const home = isTable ? (e.tBodies[0] || e) : e;      // where unplaced items live
    const isHead = r => r.tagName === 'TR' && [...r.cells].every(c => c.tagName === 'TH');
    const putBack = node => {            // back into e, at the front of the unplaced content (under a table's header rows)
      if (isTable) { const first = [...home.children].find(r => !isHead(r)); home.insertBefore(node, first || null); }
      else home.prepend(node);
    };
    if (isTable) {
      for (const c of e.children) if (/^(CAPTION|COLGROUP|THEAD)$/.test(c.tagName)) shell.append(c.cloneNode(true));
      items = [...home.children].filter(r => r.tagName === 'TR');
      target = el('tbody'); shell.append(target);
      // header rows written as <tr><th>… inside the body: repeat them, never split them off
      while (items.length && isHead(items[0])) { const h = items.shift().cloneNode(true); h.classList.add('hclone'); target.append(h); }
      if (!items.length) { shell.remove(); return 2; }
    } else items = [...e.childNodes];

    let placed = 0, li = 0;
    for (const it of items) {
      target.append(it);
      if (fits()) { if (meaningful(it)) placed++; if (it.tagName === 'LI') li++; continue; }
      it.remove();
      if (it.nodeType === 1 && it.tagName !== 'TR' && splittable(it) && !/flex|grid/.test(getComputedStyle(e).display)) {
        const r = fill(target, it);
        if (r === 1) placed++;
      }
      putBack(it);        // what is left of this item goes back first
      break;
    }
    if (placed === 0 || shell.getBoundingClientRect().height < 22) {   // undo: nothing useful fits here
      const back = isTable ? [...target.children].filter(r => !r.classList.contains('hclone')) : [...target.childNodes];
      for (let k = back.length - 1; k >= 0; k--) putBack(back[k]);
      shell.remove();
      return 2;
    }
    if (e.tagName === 'OL') e.start = parseInt(shell.getAttribute('start') || '1', 10) + li;
    e.classList.add('cont');
    return 1;
  }

  function keepWithNext() {        // a heading never stays alone at the bottom of a page
    const moved = [];
    let last = inn.lastElementChild;
    while (last && last.matches('h3, .ph, .kwn, .q, .rt, .bt, .pn')) { moved.unshift(last); last.remove(); last = inn.lastElementChild; }
    return moved;
  }

  function place(block) {
    let r = fill(inn, block);
    let guard = 0;
    while (r) {
      if (++guard > 50) { inn.append(block); over.push(cur.code + ' (boucle)'); return; }
      if (r === 2 && empty()) { inn.append(block); over.push(cur.code); return; }   // taller than a whole page
      const prev = inn;
      const carry = keepWithNext();
      const hdr = carry.find(c => c.classList.contains('ph'));
      newPage(cur.code, cur.title, cur.group, !hdr);
      if (hdr) { inn.parentElement.id = cur.code; startOf[cur.code] = n; }   // the panel now starts here
      const kept = carry.filter(c => c !== hdr);
      kept.forEach(c => inn.append(c));
      r = fill(inn, block);
      if (r === 2 && kept.length) {          // block + carried lines do not fit together: carried lines go back
        if (hdr) { prev.append(hdr); startOf[cur.code] = n - 1; inn.parentElement.removeAttribute('id'); }
        kept.forEach(c => prev.append(c));
        if (hdr) { inn.parentElement.querySelector('.ptitle').insertAdjacentHTML('beforeend', ' <span class="cont">(suite)</span>'); }
        r = fill(inn, block);
      }
    }
  }

  for (const art of [...document.querySelectorAll('#src > article')]) {
    cur = { code: art.dataset.code, title: art.dataset.title, group: art.dataset.group };
    const blocks = [...art.childNodes].filter(meaningful);
    let fresh = !inn || CFG.breakBefore.includes(cur.code);
    if (!fresh) {
      const ph = el('div', 'ph', `<span class="pc">${cur.code}</span><span class="pt"><small>${cur.group}</small>${cur.title}</span>`);
      ph.id = cur.code;
      inn.append(ph);
      if (fits()) startOf[cur.code] = n; else { ph.remove(); fresh = true; }
    }
    if (fresh) { newPage(cur.code, cur.title, cur.group, false); inn.parentElement.id = cur.code; startOf[cur.code] = n; }
    for (const b of blocks) place(b);
  }
  // tab = code at the top of the page + codes of the panels that start inside it
  document.querySelectorAll('#book .p[data-code]').forEach(p => {
    const codes = [p.dataset.code, ...[...p.querySelectorAll('.in .ph .pc')].map(x => x.textContent)].filter((c, i, a) => a.indexOf(c) === i);
    const t = p.querySelector('.tab');
    t.textContent = codes.join(' · ');
    t.classList.toggle('multi', codes.length > 1);
    t.classList.toggle('multi3', codes.length > 2);
    const pt = p.querySelector('.ptitle');                       // the title stops before a wider tab
    pt.style.right = (p.clientWidth - t.offsetLeft + 8) + 'px';
    if (pt.scrollWidth > pt.clientWidth + 1) pt.classList.add('long');   // long title: smaller, on 2 lines
  });

  if ((book.children.length) % 2) {
    n += 1;
    const p = el('div', 'p', `<div class="ptitle">Notes</div><div class="tab">N</div><div class="in">${'<div style="border-bottom:.4pt solid #999;height:7mm"></div>'.repeat(CFG.notesLines)}</div><div class="foot"><span>${CFG.notesFooter}</span><b>${n}</b></div>`);
    p.id = 'NOTES';
    book.append(p);
  }
  document.querySelectorAll('[data-pg]').forEach(s => { s.textContent = startOf[s.dataset.pg] || '?'; });
  document.getElementById('src').remove();

  const pages = [...book.children];
  for (let k = 0; k < pages.length; k += 2) {
    const s = el('section', 'sheet');
    book.insertBefore(s, pages[k]);
    s.append(pages[k]); if (pages[k + 1]) s.append(pages[k + 1]);
  }
  window.__over = over;
  window.__pages = pages.length;
  window.__paged = true;
});
