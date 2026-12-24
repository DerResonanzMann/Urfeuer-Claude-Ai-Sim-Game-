// Einstellungen, nach Bereichen geordnet
import { LISTE } from './tasten.js';
import { schalter, wahl, regler, gruppe, knopf } from './fenster.js';
export const STUFEN = ['Schnell', 'Schön', 'Sehr schön', 'Ultra', 'Max'];
// Max: Stufe Ultra, dazu jeder Schalter an und jeder Detailregler am Anschlag
export const MAX = { aa: 3, sh: 4, ao: 1, bl: 1, gr: 1, dof: 1, sp: 1, we: 1, hd: 1, lod: 2, ud: 5 };
// Geschmack statt Leistung: bleibt beim Wechsel der Stufe erhalten
export const STIL = ['hell', 'satt', 'kon', 'vig', 'wo', 'nb'], BILD = ['hell', 'satt', 'kon', 'vig'], FERNE = ['nb', 'nd', 'ud', 'lod'];
const DET = max => ({ gd: max ? 2 : 1, gr: max ? 2.5 : 1, fr: max ? 1 : .5, rs: 1 });
export const detail = DET;
export const autoAn = opt => (opt.spar ? opt.sdyn : opt.dyn) !== 0;
export function angepasst(opt, mo) { const g = opt.g || {}, D = DET(opt.max); return Object.keys(g).some(k => !STIL.includes(k) && g[k] !== (opt.max ? MAX[k] ?? VOR[k][mo ? 0 : 1][3] : opt.spar && k === 'sh' ? 0 : VOR[k][mo ? 0 : 1][opt.q])) || Object.keys(D).some(k => Math.abs((opt[k] ?? D[k]) - D[k]) > .01) }
// Vorgaben je Grafikstufe: [Handy], [PC]. Eigene Werte liegen in opt.g und gehen vor
export const VOR = { aa: [[1, 2, 2, 2], [1, 3, 3, 3]], sh: [[1, 2, 3, 3], [1, 2, 3, 4]], ao: [[0, 0, 0, 1], [0, 0, 1, 1]], bl: [[0, 1, 1, 1], [0, 1, 1, 1]], gr: [[0, 0, 0, 0], [0, 0, 1, 1]], dof: [[0, 0, 0, 0], [0, 0, 0, 1]], sp: [[0, 0, 0, 0], [0, 0, 0, 1]], we: [[0, 0, 1, 1], [0, 0, 1, 1]], hd: [[0, 0, 1, 1], [0, 0, 1, 1]], lod: [[1, 1, 1, 1], [1, 1, 1, 1]], hell: [[1, 1, 1, 1], [1, 1, 1, 1]], satt: [[1, 1, 1, 1], [1, 1, 1, 1]], kon: [[1, 1, 1, 1], [1, 1, 1, 1]], nh: [[1, 1, 1, 1], [1, 1, 1, 1]], vig: [[1, 1, 1, 1], [1, 1, 1, 1]], wo: [[1, 1, 1, 1], [1, 1, 1, 1]], nb: [[1, 1, 1, 1], [1, 1, 1, 1]], nd: [[.35, .4, .45, .5], [.45, .5, .55, .7]], ud: [[.8, 1.1, 1.2, 1.5], [1.1, 1.4, 1.8, 3]] };
export const gwert = (g, k, q, mo) => g?.[k] ?? VOR[k][mo ? 0 : 1][q];
export function einstellungen(A) { // A: opt, I, mobile, S(), V(), spielt(), tu(name, wert)
  const { opt, I, mobile } = A, g = k => gwert(opt.g, k, opt.q, mobile), pr = x => Math.round((x ?? 1) * 100);
  const tabs = [['grafik', 'auge', 'Grafik'], ['ferne', 'baum', 'Ferne und Nebel'], ['detail', 'haus', 'Details'], ['bild', 'sonne', 'Bild'], ['ton', 'ton', 'Ton'], ['hilfe', 'hand', 'Steuerung'], ['stand', 'buch', 'Spielstand']].filter(t => A.spielt() || !['stand'].includes(t[0]));
  return {
    titel: 'Einstellungen', art: 'blatt', live: 1, tabs,
    html(t) {
      const S = A.S(); if (t === 'grafik') return gruppe('Stufe', wahl('q', STUFEN.map((n, i) => [i, n]), opt.spar ? -1 : opt.max ? 4 : opt.q, 'Grafikstufe', opt.spar ? 'Gerade gilt der Sparmodus. Eine Stufe antippen schaltet ihn aus' : angepasst(opt, mobile) ? 'Angepasst. Eine Stufe antippen setzt alles zurück' : opt.max ? 'Alles an und am Anschlag, volle Auflösung. Nur für starke Geräte' : 'Stellt alle Schalter passend ein'))
        + gruppe('Leistung', schalter('spar', opt.spar, 'Sparmodus', 'Für sehr schwache Geräte: keine Schatten, weniger Gras und Ferne, kleinere Auflösung'), opt.spar ? schalter('sdyn', opt.sdyn !== 0, 'Auflösung im Sparmodus anpassen', 'Automatisch kleiner, wenn es ruckelt. Aus: Es gilt fest der Regler darunter') : schalter('dyn', opt.dyn !== 0, 'Dynamische Auflösung', 'Senkt die Auflösung, wenn es ruckelt, und hebt sie wieder an'), autoAn(opt) && wahl('zf', [[30, '30'], [45, '45'], [60, '60']], opt.zf || 30, 'Gewünschte Bilder pro Sekunde'), regler('rs', 40, 200, 5, pr(opt.rs), 'Auflösung'), schalter('fps', opt.fps, 'Bildrate anzeigen'))
        + gruppe('Licht und Schatten', wahl('g.sh', [[0, 'Aus'], [1, 'Niedrig'], [2, 'Mittel'], [3, 'Hoch'], [4, 'Ultra']], g('sh'), 'Schatten'), schalter('g.ao', g('ao'), 'Weiche Schatten in Ecken', 'Mehr Tiefe, kostet Leistung'), schalter('g.bl', g('bl'), 'Leuchten', 'Heller Schein um Feuer, Lampen und Himmel'), regler('g.wo', 0, 150, 10, pr(g('wo')), 'Wolkenschatten', ' %', '0 schaltet sie aus'), schalter('g.gr', g('gr'), 'Lichtstrahlen der Sonne', 'Kostet Leistung'))
        + gruppe('Kanten', wahl('g.aa', [[0, 'Aus'], [1, 'Einfach'], [2, 'Gut'], [3, 'Sehr gut']], g('aa'), 'Kantenglättung'));
      if (t === 'detail') return gruppe('Modelle', schalter('g.nh', g('nh'), 'Neue Häuser', 'Häuser aus der Bauapp mit 15 Ausbaustufen. Aus: die bisherigen Häuser'), schalter('g.hd', g('hd'), 'Feine Modelle und Texturen', 'Lädt mehr Daten und braucht mehr Speicher'))
        + gruppe('Gras', regler('gd', 10, 200, 10, pr(opt.gd), 'Dichte'), regler('gr', 40, 250, 10, pr(opt.gr), 'Sichtweite'))
        + gruppe('Wasser', schalter('g.we', g('we'), 'Wellen und Schaum'), schalter('g.sp', g('sp'), 'Spiegelungen', 'Kostet viel Leistung')) + gruppe('Kamera', schalter('g.dof', g('dof'), 'Unschärfe ganz nah', 'Wie bei einer Kamera, wenn du nah dran bist'));
      if (t === 'bild') return gruppe('Farben', regler('g.hell', 60, 150, 5, pr(g('hell')), 'Helligkeit'), regler('g.satt', 40, 160, 5, pr(g('satt')), 'Farbkraft'), regler('g.kon', 60, 150, 5, pr(g('kon')), 'Kontrast'), schalter('g.vig', g('vig'), 'Dunklere Bildränder'), BILD.some(k => opt.g?.[k] !== undefined) && '<div class="kg">' + knopf('neu.bild', I.zurueck || I.stern, 'Farben zurücksetzen') + '</div>')
        + gruppe('Kamera', regler('wz', 40, 250, 10, pr(opt.wz), 'Abstand beim Laufen')) + gruppe('Anzeige', schalter('say', opt.say !== 0, 'Sprechblasen'), (document.fullscreenEnabled || document.webkitFullscreenEnabled) && schalter('full', document.fullscreenElement || document.webkitFullscreenElement, 'Vollbild'));
      if (t === 'ferne') return gruppe('Nebel', regler('g.nb', 0, 250, 10, pr(g('nb')), 'Stärke', ' %', 'Ein Grundnebel ist immer da. Regen, Schnee und der Morgen machen ihn dichter'), regler('g.nd', 10, 300, 10, pr(g('nd')), 'Beginnt ab', ' m'))
        + gruppe('Unschärfe und Auflösung', regler('g.ud', 40, 500, 10, pr(g('ud')), 'Beginnt ab', ' m', 'Davor ist alles scharf. Liegt nie vor dem Nebel'), regler('uf', 0, 200, 10, pr(opt.uf), 'Stärke der Unschärfe', ' %'), regler('fr', 20, 100, 5, Math.round((opt.fr ?? .5) * 100), 'Auflösung der Ferne', ' %', 'Kleiner ist schneller'))
        + gruppe('Modelle', regler('g.lod', 50, 200, 10, pr(g('lod')), 'Feine Modelle bis', ' %', 'Wie weit weg Häuser, Bäume und Menschen fein bleiben')) + (FERNE.some(k => opt.g?.[k] !== undefined) ? '<div class="kg">' + knopf('neu.ferne', I.zurueck || I.stern, 'Nebel und Ferne zurücksetzen') + '</div>' : '');
      if (t === 'ton') return gruppe('Ton', schalter('ton', !opt.m, 'Ton'), regler('vol', 0, 100, 5, pr(opt.vol), 'Lautstärke'));
      if (t === 'hilfe') { if (mobile) return gruppe('Von oben', ...['Ein Finger: Karte verschieben', 'Zwei Finger: zoomen, drehen und neigen', 'Antippen: Menschen und Häuser ansehen'].map(x => `<p class="li2">${x}</p>`)) + gruppe('Beim Laufen', ...['Links: laufen, rechts: umsehen', 'Gelber Knopf: das Naheliegende tun, Punkte: alles andere'].map(x => `<p class="li2">${x}</p>`)); const L = l => '<div class="tl">' + l.map(([a, b]) => `<b>${a}</b><span>${b}</span>`).join('') + '</div>', an = opt.maus !== 0; return gruppe('Maus', schalter('maus', an, 'Maus dreht die Kamera direkt', an ? 'Einmal ins Bild klicken, dann ohne gedrückte Taste umsehen' : 'Aus: ziehen mit gedrückter Maustaste'), an && regler('mausT', .3, 3, .1, opt.mausT || 1, 'Mausempfindlichkeit', 'x'), an && schalter('mausU', opt.mausU, 'Oben und unten vertauschen')) + gruppe('Von oben', L(LISTE.oben)) + gruppe('Beim Laufen', L(LISTE.lauf)) }
      return gruppe('Spielstand', '<div class="kg">' + knopf('save', I.stern, 'Jetzt speichern') + knopf('sichern', I.karte, 'Als Datei sichern') + knopf('laden', I.buch, 'Aus Datei laden') + knopf('log', I.buch, 'Chronik lesen') + knopf('home', I.haus, 'Zum Hauptmenü') + '</div>');
    },
    klick(f, w) { if (!f) return; const n = w === undefined ? undefined : +w; if (f.startsWith('g.')) { opt.g = { ...opt.g, [f.slice(2)]: n }; A.tu('g', f.slice(2)) } else A.tu(f, n) },
    wert(f, x) { if (f.startsWith('g.')) { opt.g = { ...opt.g, [f.slice(2)]: x / 100 }; A.tu('g', f.slice(2)) } else A.tu(f, x / 100) }
  };
}
