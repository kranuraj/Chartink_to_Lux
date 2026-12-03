// Chartink to Lux — adds a Lux chart icon next to NSE stock symbols on Chartink.
(() => {
  const LUX_BASE = 'https://luxboom-txfl.vercel.app/chart/NSE/';
  const ICON_SVG = '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>';
  const MARK = 'data-lux-done';

  // NSE tickers: letters/digits plus & - _ ; must contain a letter.
  // Purely numeric codes are BSE scrip codes, which Lux does not support.
  const isNseSymbol = (s) => /^[A-Z0-9&_-]{1,20}$/.test(s) && /[A-Z]/.test(s);

  function makeIcon(symbol) {
    const a = document.createElement('a');
    a.href = LUX_BASE + encodeURIComponent(symbol);
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    a.className = 'lux-link';
    a.title = `Open ${symbol} on Lux`;
    a.addEventListener('click', (e) => e.stopPropagation()); // don't trigger Chartink row handlers
    a.innerHTML = ICON_SVG;
    return a;
  }

  function addLuxLinks() {
    document.querySelectorAll('tr').forEach((row) => {
      if (row.hasAttribute(MARK)) return;
      const cells = row.querySelectorAll('td');
      if (cells.length < 3) return;

      let symbol = '';
      let target = null;

      // 1) Prefer Chartink's own stock link (…/stocks/SYMBOL.html), any column.
      const stockLink = row.querySelector('a[href*="/stocks/"]');
      if (stockLink) {
        const m = stockLink.getAttribute('href').match(/\/stocks\/([^/.?#]+)/i);
        const candidate = (m ? decodeURIComponent(m[1]) : stockLink.textContent).trim().toUpperCase();
        if (isNseSymbol(candidate)) { symbol = candidate; target = stockLink; }
      }

      // 2) Fall back to the original repo's logic: the symbol column (index 2).
      if (!symbol) {
        const cell = cells[2];
        const link = cell.querySelector('a');
        const text = (link ? link.textContent : cell.textContent).trim();
        if (isNseSymbol(text)) { symbol = text; target = link || cell; }
      }

      if (!symbol || !target) return;
      row.setAttribute(MARK, '1');
      const icon = makeIcon(symbol);
      if (target.tagName === 'TD') target.appendChild(icon);
      else target.insertAdjacentElement('afterend', icon);
    });
  }

  // Chartink re-renders tables (scan refresh, pagination, sorting): watch and re-apply, debounced.
  let timer = null;
  new MutationObserver(() => {
    clearTimeout(timer);
    timer = setTimeout(addLuxLinks, 150);
  }).observe(document.body, { childList: true, subtree: true });

  addLuxLinks();
})();
