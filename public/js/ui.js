// Küçük arayüz yardımcıları: HTML kaçışı, alt menü (sheet), onay penceresi, bildirim.

export function esc(s) {
  return String(s ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

/** Soru/açıklama metni: HTML kaçışı + **kalın** + __altı çizili__ desteği. Satır sonları CSS ile korunur. */
export function rich(s) {
  return esc(s)
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/__(.+?)__/g, '<u>$1</u>');
}

const overlay = () => document.getElementById('overlay');

function close(el) {
  el.remove();
}

/** Alttan açılan menü. actions: [{label, icon, value, danger}] → seçilen value (veya null) */
export function sheet(title, actions) {
  return new Promise((resolve) => {
    const el = document.createElement('div');
    el.className = 'backdrop';
    el.innerHTML = `
      <div class="sheet" role="dialog" aria-modal="true">
        <div class="grab"></div>
        ${title ? `<h3>${esc(title)}</h3>` : ''}
        ${actions
          .map(
            (a, i) => `<button class="action ${a.danger ? 'danger' : ''}" data-i="${i}">
              <span class="ai">${a.icon || ''}</span>${esc(a.label)}</button>`
          )
          .join('')}
        <button class="btn mt" data-cancel>Vazgeç</button>
      </div>`;
    el.addEventListener('click', (e) => {
      const b = e.target.closest('[data-i]');
      if (b) {
        close(el);
        resolve(actions[+b.dataset.i].value);
      } else if (e.target === el || e.target.closest('[data-cancel]')) {
        close(el);
        resolve(null);
      }
    });
    overlay().appendChild(el);
  });
}

/** Özel içerikli alt panel. render(el, done) içeriği doldurur; done(value) ile kapanır. */
export function customSheet(html, bind) {
  return new Promise((resolve) => {
    const el = document.createElement('div');
    el.className = 'backdrop';
    el.innerHTML = `<div class="sheet" role="dialog" aria-modal="true"><div class="grab"></div>${html}</div>`;
    const done = (v) => {
      close(el);
      resolve(v);
    };
    el.addEventListener('click', (e) => {
      if (e.target === el || e.target.closest('[data-cancel]')) done(null);
    });
    overlay().appendChild(el);
    bind?.(el, done);
  });
}

export function confirmDialog({ title, message, ok = 'Tamam', cancel = 'Vazgeç', danger = false }) {
  return new Promise((resolve) => {
    const el = document.createElement('div');
    el.className = 'backdrop centered';
    el.innerHTML = `
      <div class="dialog" role="alertdialog" aria-modal="true">
        <h3>${esc(title)}</h3>
        ${message ? `<p>${esc(message)}</p>` : ''}
        <div class="btn-row">
          <button class="btn" data-v="0">${esc(cancel)}</button>
          <button class="btn ${danger ? 'danger' : 'primary'}" data-v="1">${esc(ok)}</button>
        </div>
      </div>`;
    el.addEventListener('click', (e) => {
      const b = e.target.closest('[data-v]');
      if (b || e.target === el) {
        close(el);
        resolve(b?.dataset.v === '1');
      }
    });
    overlay().appendChild(el);
  });
}

export function promptDialog({ title, value = '', placeholder = '', ok = 'Kaydet' }) {
  return new Promise((resolve) => {
    const el = document.createElement('div');
    el.className = 'backdrop centered';
    el.innerHTML = `
      <form class="dialog">
        <h3>${esc(title)}</h3>
        <input class="input" name="v" value="${esc(value)}" placeholder="${esc(placeholder)}" maxlength="40" autocomplete="off" required>
        <div class="btn-row mt">
          <button class="btn" type="button" data-cancel>Vazgeç</button>
          <button class="btn primary" type="submit">${esc(ok)}</button>
        </div>
      </form>`;
    const form = el.querySelector('form');
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const v = form.v.value.trim();
      if (!v) return;
      close(el);
      resolve(v);
    });
    el.addEventListener('click', (e) => {
      if (e.target === el || e.target.closest('[data-cancel]')) {
        close(el);
        resolve(null);
      }
    });
    overlay().appendChild(el);
    setTimeout(() => form.v.focus(), 50);
  });
}

let toastTimer;
export function toast(msg) {
  document.querySelector('.toast')?.remove();
  const el = document.createElement('div');
  el.className = 'toast';
  el.textContent = msg;
  document.body.appendChild(el);
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.remove(), 2400);
}

export function fmtDate(ts) {
  return new Date(ts).toLocaleString('tr-TR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

export function fmtDuration(ms) {
  const s = Math.max(0, Math.round(ms / 1000));
  const m = Math.floor(s / 60);
  return m ? `${m} dk ${s % 60} sn` : `${s} sn`;
}
