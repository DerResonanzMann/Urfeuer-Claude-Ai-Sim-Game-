// Einstellungen, nach Bereichen geordnet
import { REGELN } from './regeln.js';
import { schalter, wahl, regler, gruppe, knopf } from './fenster.js';
export const STUFEN = ['Schnell', 'Schön', 'Sehr schön', 'Ultra'];
// Vorgaben je Grafikstufe: [Handy], [PC]. Eigene Werte liegen in opt.g und gehen vor
export const VOR = { aa: [[1, 2, 2, 2], [1, 3, 3, 3]], sh: [[1, 2, 3, 3], [1, 2, 3, 4]], ao: [[0, 0, 0, 1], [0, 0, 1, 1]], bl: [[0, 1, 1, 1], [0, 1, 1, 1]], gr: [[0, 0, 0, 0], [0, 0, 1, 1]], dof: [[0, 0, 0, 0], [0, 0, 0, 1]], sp: [[0, 0, 0, 0], [0, 0, 0, 1]], we: [[0, 0, 1, 1], [0, 0, 1, 1]], hd: [[0, 0, 1, 1], [0, 0, 1, 1]], lod: [[1, 1, 1, 1], [1, 1, 1, 1]], hell: [[1, 1, 1, 1], [1, 1, 1, 1]], satt: [[1, 1, 1, 1], [1, 1, 1, 1]], kon: [[1, 1, 1, 1], [1, 1, 1, 1]], vig: [[1, 1, 1, 1], [1, 1, 1, 1]], wo: [[1, 1, 1, 1], [1, 1, 1, 1]] };
export const gwert = (g, k, q, mo) => g?.[k] ?? VOR[k][mo ? 0 : 1][q];
export function einstellungen(A) { // A: opt, I, mobile, S(), V(), spielt(), tu(name, wert)
  const { opt, I, mobile } = A, g = k => gwert(opt.g, k, opt.q, mobile), pr = x => Math.round((x ?? 1) * 100);
  const tabs = [['grafik', 'auge', 'Grafik'], ['detail', 'baum', 'Details'], ['bild', 'sonne', 'Bild'], ['spiel', 'krone', 'Spiel'], ['ton', 'ton', 'Ton'], ['hilfe', 'hand', 'Steuerung'], ['stand', 'buch', 'Spielstand']].filter(t => A.spielt() || !['spiel', 'stand'].includes(t[0]));
  return {
    titel: 'Einstellungen', tabs,
    html(t) {
      const S = A.S(); if (t === 'grafik') return gruppe('Stufe', wahl('q', STUFEN.map((n, i) => [i, n]), opt.q, 'Grafikstufe', opt.g && Object.keys(opt.g).length ? 'Angepasst. Eine Stufe antippen setzt alles zurück' : 'Stellt alle Schalter passend ein'))
        + gruppe('Leistung', schalter('dyn', opt.dyn !== 0, 'Dynamische Auflösung', 'Senkt die Auflösung, wenn es ruckelt, und hebt sie wieder an'), opt.dyn !== 0 && wahl('zf', [[30, '30'], [45, '45'], [60, '60']], opt.zf || 30, 'Gewünschte Bilder pro Sekunde'), regler('rs', 40, 200, 5, pr(opt.rs), 'Auflösung'), schalter('fps', opt.fps, 'Bildrate anzeigen'))
        + gruppe('Licht und Schatten', wahl('g.sh', [[0, 'Aus'], [1, 'Niedrig'], [2, 'Mittel'], [3, 'Hoch'], [4, 'Ultra']], g('sh'), 'Schatten'), schalter('g.ao', g('ao'), 'Weiche Schatten in Ecken', 'Mehr Tiefe, kostet Leistung'), schalter('g.bl', g('bl'), 'Leuchten', 'Heller Schein um Feuer, Lampen und Himmel'), schalter('g.wo', g('wo'), 'Wolkenschatten', 'Ziehen mit dem Wind über das Land'), schalter('g.gr', g('gr'), 'Lichtstrahlen der Sonne', 'Kostet Leistung'))
        + gruppe('Kanten', wahl('g.aa', [[0, 'Aus'], [1, 'Einfach'], [2, 'Gut'], [3, 'Sehr gut']], g('aa'), 'Kantenglättung'));
      if (t === 'detail') return gruppe('Modelle', schalter('g.hd', g('hd'), 'Feine Modelle und Texturen', 'Lädt mehr Daten und braucht mehr Speicher'), regler('g.lod', 50, 200, 10, pr(g('lod')), 'Detail-Reichweite', ' %', 'Wie weit weg Häuser, Bäume und Menschen fein bleiben'))
        + gruppe('Gras', regler('gd', 10, 200, 10, pr(opt.gd), 'Dichte'), regler('gr', 40, 250, 10, pr(opt.gr), 'Sichtweite'))
        + gruppe('Wasser', schalter('g.we', g('we'), 'Wellen und Schaum'), schalter('g.sp', g('sp'), 'Spiegelungen', 'Kostet viel Leistung'))
        + gruppe('Ferne', regler('uf', 0, 200, 10, pr(opt.uf), 'Unschärfe in der Ferne', ' %', '0 schaltet sie ganz aus'), regler('fr', 20, 100, 5, Math.round((opt.fr ?? .5) * 100), 'Auflösung in der Ferne', ' %', 'Kleiner ist schneller'), schalter('g.dof', g('dof'), 'Unschärfe ganz nah', 'Wie bei einer Kamera, wenn du nah dran bist'));
      if (t === 'bild') return gruppe('Farben', regler('g.hell', 60, 150, 5, pr(g('hell')), 'Helligkeit'), regler('g.satt', 40, 160, 5, pr(g('satt')), 'Farbkraft'), regler('g.kon', 60, 150, 5, pr(g('kon')), 'Kontrast'), schalter('g.vig', g('vig'), 'Dunklere Bildränder'))
        + gruppe('Kamera', regler('wz', 40, 250, 10, pr(opt.wz), 'Abstand beim Laufen')) + gruppe('Anzeige', schalter('say', opt.say !== 0, 'Sprechblasen'), (document.fullscreenEnabled || document.webkitFullscreenEnabled) && schalter('full', document.fullscreenElement || document.webkitFullscreenElement, 'Vollbild'));
      if (t === 'spiel') { const R = f => REGELN.filter(r => r[1] === f).map(([k, , n, h, o]) => wahl('r.' + k, o, S.R(k), n, h));
        return `<p class="hi">Gilt für diese Welt und wird mit ihr gespeichert. Jetzt leben hier ${S.alive} Menschen: ${S.stat.born} Geburten, ${S.stat.dead} Todesfälle, ${S.stat.trees} gefällte Bäume.</p>`
          + gruppe('Menschen', wahl('pop', [110, 200, 300, 500].map(n => [n, String(n)]), opt.pop, 'Höchstens so viele', mobile ? 'Ab 300 kann es auf dem Handy ruckeln' : ''), ...R('Menschen'))
          + gruppe('Bauen und Orte', wahl('teile', [[1, 'Jedes Teil einzeln'], [0, 'Einfacher']], S.teile ?? 1, 'So wird gebaut', 'Einzeln: Jedes Teil wird geholt und an seine Stelle gesetzt, hoch oben mit Leiter und Gerüst'), ...R('Orte'))
          + gruppe('Natur', ...R('Natur'))
          + gruppe('Gefahren', wahl('warOn', [[0, 'Aus'], [.5, 'Selten'], [1, 'Normal'], [2, 'Oft']], S.warOn, 'Kriege'), wahl('disOn', [[0, 'Aus'], [.5, 'Selten'], [1, 'Normal'], [2, 'Oft']], S.disOn, 'Katastrophen')) }
      if (t === 'ton') return gruppe('Ton', schalter('ton', !opt.m, 'Ton'), regler('vol', 0, 100, 5, pr(opt.vol), 'Lautstärke'));
      if (t === 'hilfe') return gruppe('Von oben', ...(mobile ? ['Ein Finger: Karte verschieben', 'Zwei Finger: zoomen, drehen und neigen', 'Antippen: Menschen und Häuser ansehen'] : ['Linke Maustaste: verschieben', 'Rechte Maustaste: drehen und neigen', 'Mausrad: zoomen, W A S D: bewegen, Q E: drehen', 'Leertaste: Zeit anhalten, 1 bis 8: Tempo', 'M: Karte, H: alles ausblenden, L: selbst laufen']).map(x => `<p class="li2">${x}</p>`)) + gruppe('Beim Laufen', ...(mobile ? ['Links: laufen, rechts: umsehen', 'Gelber Knopf: das Naheliegende tun, Punkte: alles andere'] : ['W A S D: laufen, Umschalt: rennen, Leertaste: springen', 'E: Aktion, R: zweite Aktion, Q: alle Möglichkeiten', 'F: angreifen, C: blocken, V: ausweichen, Esc: beenden']).map(x => `<p class="li2">${x}</p>`));
      return gruppe('Spielstand', '<div class="kg">' + knopf('save', I.stern, 'Jetzt speichern') + knopf('sichern', I.karte, 'Als Datei sichern') + knopf('laden', I.buch, 'Aus Datei laden') + knopf('log', I.buch, 'Chronik lesen') + knopf('home', I.haus, 'Zum Hauptmenü') + '</div>');
    },
    klick(f, w) { if (!f) return; const n = w === undefined ? undefined : +w; if (f.startsWith('g.')) { opt.g = { ...opt.g, [f.slice(2)]: n }; A.tu('g', f.slice(2)) } else A.tu(f, n) },
    wert(f, x) { if (f.startsWith('g.')) { opt.g = { ...opt.g, [f.slice(2)]: x / 100 }; A.tu('g', f.slice(2)) } else A.tu(f, x / 100) }
  };
}
