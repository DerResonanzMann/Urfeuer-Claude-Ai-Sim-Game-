// Großes Fenster mit Kategorien: für Einstellungen und Wirtschaft
const ic = (I, k) => I[k] || I.info || '';
export class Fenster {
  constructor(I) { this.I = I; const e = this.el = document.createElement('div'); e.id = 'fen'; e.hidden = true; e.innerHTML = '<div class="fb box" role="dialog" aria-modal="true"><header><h2></h2><button class="ib" data-zu aria-label="Schließen"></button></header><nav></nav><main></main></div>'; document.body.append(e); e.querySelector('[data-zu]').innerHTML = I.zu; e.addEventListener('click', q => { if (q.target === e || q.target.closest('[data-zu]')) { this.zu(); return } const n = q.target.closest('[data-tab]'); if (n) { this.tab = n.dataset.tab; this.d.klick?.(null); this.neu(1); return } const b = q.target.closest('[data-f]'); if (b && b.tagName !== 'INPUT') { this.d.klick?.(b.dataset.f, b.dataset.w, b); this.neu() } }); e.addEventListener('input', q => { const t = q.target; if (t.type === 'range') { const o = t.parentElement.querySelector('output'); if (o) o.textContent = this.zeig(t) } }); e.addEventListener('change', q => { const t = q.target; if (t.dataset.f) { this.d.wert?.(t.dataset.f, t.type === 'range' ? +t.value : t.value); if (t.type !== 'range') this.neu() } }); addEventListener('keydown', q => { if (q.key === 'Escape' && !e.hidden) { q.stopImmediatePropagation(); this.zu() } }, true) }
  zeig(t) { return `${t.value}${t.dataset.e || ''}` }
  // d: {titel, tabs:[[k,icon,name]], html(tab), klick(f,w), wert(f,x), takt}
  auf(d, tab) { this.d = d; this.tab = tab || d.tabs[0][0]; this.el.hidden = false; this.el.className = d.art || ''; this.neu(1) }
  zu() { this.el.hidden = true; const d = this.d; this.d = null; d?.zu?.() }
  get offen() { return !this.el.hidden }
  neu(oben) { const d = this.d; if (!d) return; const E = this.el, m = E.querySelector('main'), y = m.scrollTop; E.querySelector('h2').textContent = typeof d.titel === 'function' ? d.titel() : d.titel; const n = d.tabs.map(([k, i, t]) => `<button data-tab="${k}" class="${k === this.tab ? 'on' : ''}">${ic(this.I, i)}<span>${t}</span></button>`).join(''); const N = E.querySelector('nav'); if (N.h !== n) { N.h = n; N.innerHTML = n; N.querySelector('.on')?.scrollIntoView?.({ inline: 'nearest', block: 'nearest' }) } const h = d.html(this.tab); if (m.h !== h || oben) { m.h = h; m.innerHTML = h; m.scrollTop = oben ? 0 : y } d.danach?.(m, this.tab) }
}
// Bausteine
export const zeile = (n, c, s = '') => `<div class="z"><div><b>${n}</b>${s ? `<small>${s}</small>` : ''}</div>${c}</div>`;
export const schalter = (f, an, n, s) => zeile(n, `<button class="sw ${an ? 'on' : ''}" data-f="${f}" data-w="${an ? 0 : 1}" role="switch" aria-checked="${!!an}" aria-label="${n}"><i></i></button>`, s);
export const wahl = (f, L, x, n, s) => `<div class="z v"><div><b>${n}</b>${s ? `<small>${s}</small>` : ''}</div><div class="sg">${L.map(([w, t]) => `<button data-f="${f}" data-w="${w}" class="${w === x ? 'on' : ''}">${t}</button>`).join('')}</div></div>`;
export const regler = (f, a, b, st, x, n, e = ' %', s) => `<div class="z v"><div><b>${n}</b>${s ? `<small>${s}</small>` : ''}</div><label><input type="range" data-f="${f}" data-e="${e}" min="${a}" max="${b}" step="${st}" value="${x}" aria-label="${n}"><output>${x}${e}</output></label></div>`;
export const gruppe = (t, ...L) => `<section><h3>${t}</h3>${L.filter(Boolean).join('')}</section>`;
export const knopf = (f, i, t, k = '') => `<button class="kn ${k}" data-f="${f}">${i}<span>${t}</span></button>`;
