// Fenster für diese eine Welt: Zeit und Feste ausprobieren, Regeln für Menschen, Orte, Natur und Gefahren
import { wahl, gruppe, knopf } from './fenster.js';
import { REGELN } from './regeln.js';
import { FESTE } from './feste.js';
const MIT = [...FESTE.slice(0, 3), ['advent', 'Weihnachtsmarkt'], ...FESTE.slice(3)];
const SEAS = [['Frühling', 'baum'], ['Sommer', 'sonne'], ['Herbst', 'wind'], ['Winter', 'schnee']], ZEIT = [[6.5, 'Morgen'], [12, 'Mittag'], [17.5, 'Abend'], [22, 'Nacht']], HAEUF = [[0, 'Aus'], [.5, 'Selten'], [1, 'Normal'], [2, 'Oft']];
const FI = { fruehling: 'baum', sonnwend: 'feuer', ernte: 'essen', advent: 'haus', weihnacht: 'geschenk', silvester: 'stern' };
export function weltfenster(A) { // A: opt, I, mobile, S(), tu(name, wert), sprung(art, wert)
  const { opt, I, mobile } = A, R = f => REGELN.filter(r => r[1] === f && !['jahr', 'wetter', 'feste'].includes(r[0])).map(([k, , n, h, o]) => wahl('r.' + k, o, A.S().R(k), n, h));
  return {
    titel: 'Diese Welt', takt: 1, art: 'blatt links', tabs: [['zeit', 'sonne', 'Zeit und Feste'], ['leben', 'menschen', 'Menschen'], ['orte', 'haus', 'Orte'], ['natur', 'baum', 'Natur'], ['gefahr', 'schwert', 'Gefahren']],
    html(t) {
      const S = A.S(), d = S.datum; if (t === 'zeit') return `<p class="tx"><b>${d.lang}, Jahr ${S.year}</b><br>${SEAS[Math.floor(S.season)][0]}, ${Math.round(S.temp())} Grad</p>`
        + gruppe('Fest jetzt feiern', '<div class="kg">' + MIT.map(f => knopf('f.' + f[0], I[FI[f[0]]] || I.stern, f[1])).join('') + '</div>', '<p class="hi">Springt zum Tag des Festes. Schmuck und Marktstände stehen dann schon. Der Weihnachtsmarkt läuft jedes Jahr vom 6. bis zum 14. Dezember. Menschen altern dabei nicht.</p>')
        + gruppe('Zur Jahreszeit springen', '<div class="kg">' + SEAS.map(([n, i], k) => knopf('j.' + k, I[i], n)).join('') + '</div>') + gruppe('Uhrzeit', '<div class="kg">' + ZEIT.map(([h, n]) => knopf('u.' + h, h > 20 || h < 5 ? I.mond : I.sonne, n)).join('') + '</div>')
        + gruppe('Wetter, Jahreszeit und Feste auf Dauer', ...REGELN.filter(r => ['jahr', 'wetter', 'feste'].includes(r[0])).map(([k, , n, h, o]) => wahl('r.' + k, o, S.R(k), n, k === 'jahr' ? 'Hält die Jahreszeit fest' : h)));
      if (t === 'leben') return `<p class="tx">Jetzt leben hier ${S.alive} Menschen. ${S.stat.born} Geburten, ${S.stat.dead} Todesfälle.</p>` + gruppe('Menschen', wahl('pop', [110, 200, 300, 500, 1000, 1500].map(n => [n, String(n)]), opt.pop, 'Höchstens so viele', mobile ? 'Ab 300 kann es auf dem Handy ruckeln' : 'Ab 1000 braucht es einen schnellen Rechner'), ...R('Menschen'));
      if (t === 'orte') return gruppe('Bauen und Orte', wahl('teile', [[1, 'Jedes Teil einzeln'], [0, 'Einfacher']], S.teile ?? 1, 'So wird gebaut', 'Einzeln: Jedes Teil wird an seine Stelle getragen, hoch oben mit Leiter und Gerüst'), ...R('Orte'));
      if (t === 'natur') return gruppe('Natur', ...R('Natur')); return gruppe('Gefahren', wahl('warOn', HAEUF, S.warOn, 'Kriege'), wahl('disOn', HAEUF, S.disOn, 'Katastrophen'));
    },
    klick(f, w) { if (!f) return; if (/^[fju]\./.test(f)) A.sprung(f[0], f.slice(2)); else A.tu(f, +w) }
  };
}
