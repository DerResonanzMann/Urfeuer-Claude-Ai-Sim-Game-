// Oberfläche ändern, ohne sie neu aufzubauen: Nur was sich wirklich unterscheidet, wird angefasst. So blinkt nichts und Regler bleiben in der Hand
const T = document.createElement('template');
const gleich = (a, b) => a.nodeType === b.nodeType && a.nodeName === b.nodeName;
function abgleich(a, b) {
  if (a.nodeType === 3) { if (a.data !== b.data) a.data = b.data; return } if (a.nodeType !== 1) return; if (a.nodeName.toLowerCase() === 'svg' || a.nodeName === 'IMG') { if (a.outerHTML !== b.outerHTML) a.replaceWith(b.cloneNode(true)); return }
  for (const { name, value } of [...b.attributes]) if (a.getAttribute(name) !== value) { a.setAttribute(name, value); if (name === 'value' && a !== document.activeElement) a.value = value } for (const { name } of [...a.attributes]) if (!b.hasAttribute(name)) a.removeAttribute(name); kinder(a, b)
}
function kinder(a, b) { const A = [...a.childNodes], B = [...b.childNodes]; for (let i = 0; i < Math.max(A.length, B.length); i++) { if (!B[i]) A[i].remove(); else if (!A[i]) a.append(B[i]); else if (gleich(A[i], B[i])) abgleich(A[i], B[i]); else A[i].replaceWith(B[i]) } }
export function setz(el, html) { if (el.h_ === html && el.childNodes.length) return; el.h_ = html; T.innerHTML = html; kinder(el, T.content) }
