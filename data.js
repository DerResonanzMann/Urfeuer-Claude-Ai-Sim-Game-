// Spieldaten: Rohstoffe, Gebäude, Berufe, Namen
export const RES = { holz: 'Holz', stein: 'Stein', kohle: 'Kohle', fleisch: 'Fleisch', essen: 'Essen', wasser: 'Wasser', leder: 'Leder', balken: 'Balken', bretter: 'Bretter', quader: 'Quader', lehm: 'Lehm', ziegel: 'Ziegel', glas: 'Glas', moebel: 'Möbel', korn: 'Korn', eisen: 'Eisen', energie: 'Energie', geld: 'Geld' };
export const AGES = ['Lagerfeuerzeit', 'Holzzeit', 'Handwerkszeit', 'Marktzeit', 'Dampfzeit', 'Moderne'];
export const AGE_NEED = [{ pop: 4, wissen: 24, holz: 14 }, { pop: 10, wissen: 110, holz: 24, stein: 16 }, { pop: 13, wissen: 340, bretter: 24, quader: 24, kohle: 6 }, { pop: 17, wissen: 760, bretter: 34, quader: 34, eisen: 12 }, { pop: 21, wissen: 1500, quader: 50, eisen: 44 }];
// w/d: Grundfläche, beds: Schlafplätze, cap: Lagerplatz
export const BD = {
  feuer: { n: 'Lagerfeuer', age: 0, m: ['campfire'], w: 1.6, d: 1.6, cost: { holz: 2 } },
  zelt: { n: 'Zelt', age: 0, m: ['tent_a', 'tent_b', 'tent_c'], w: 3.8, d: 3.6, beds: 3, cost: { holz: 8  } },
  lager0: { n: 'Offenes Lager', age: 0, m: ['store0'], w: 5.2, d: 3.6, cap: 60, store: 1, cost: { holz: 12  } },
  huette: { n: 'Blockhütte', age: 1, m: ['hut_a', 'hut_b', 'hut_c'], w: 5, d: 4.4, beds: 4, cost: { holz: 21, stein: 6  } },
  lager1: { n: 'Lagerhaus', age: 1, m: ['store1'], w: 6.8, d: 5.2, cap: 160, store: 1, cost: { holz: 27, stein: 12  } },
  brunnen: { n: 'Brunnen', age: 1, m: ['well'], w: 2, d: 2, cost: { holz: 4, stein: 12  } },
  jagd: { n: 'Jagdhütte', age: 1, m: ['hunter'], w: 5.6, d: 3.8, job: 'jagen', cost: { holz: 15, stein: 3  } },
  feld: { n: 'Feld', age: 1, m: [], w: 10, d: 7, job: 'farm', cost: { holz: 4 } },
  haus: { n: 'Fachwerkhaus', age: 2, m: ['house_a', 'house_b', 'house_c'], w: 5.8, d: 5, beds: 5, cost: { balken: 8, bretter: 8, ziegel: 5, stein: 9, quader: 6 } },
  schmiede: { n: 'Schmiede', age: 2, m: ['smithy'], w: 7.6, d: 5.4, job: 'schmied', cost: { bretter: 12, stein: 24  } },
  schneider: { n: 'Schneiderei', age: 2, m: ['tailor'], w: 7.6, d: 5.4, job: 'schneider', cost: { bretter: 18, stein: 9  } },
  scheune: { n: 'Scheune', age: 2, m: ['barn'], w: 7.8, d: 5.4, cap: 160, cost: { holz: 15, balken: 12, bretter: 10, stein: 10 } },
  halle: { n: 'Ratshalle', age: 2, m: ['hall'], w: 9.2, d: 7.6, cost: { balken: 12, bretter: 13, ziegel: 8, quader: 24 } },
  mine: { n: 'Bergwerk', age: 1, m: ['mine'], w: 5, d: 4.2, job: 'kohle', cost: { holz: 21  } },
  stadthaus: { n: 'Stadthaus', age: 3, m: ['town_a', 'town_b', 'town_c'], w: 6.2, d: 5.2, beds: 7, cost: { balken: 8, bretter: 12, ziegel: 8, glas: 4, quader: 22 } },
  markt: { n: 'Wochenmarkt', age: 2, m: ['market'], w: 7.6, d: 6, job: 'handel', cost: { balken: 8, bretter: 13, leder: 6 } },
  muehle: { n: 'Windmühle', age: 3, m: ['mill'], w: 5, d: 5, cost: { bretter: 27, quader: 21  } },
  schule: { n: 'Schule', age: 3, m: ['school'], w: 6.2, d: 5, job: 'lehrer', cost: { balken: 8, bretter: 8, ziegel: 7, glas: 3, quader: 10 } },
  burg: { n: 'Burg', age: 3, m: ['keep'], w: 10.8, d: 9, cost: { balken: 12, bretter: 14, ziegel: 8, quader: 34, stein: 22 } },
  laterne: { n: 'Laterne', age: 2, m: ['lantern', 'mlamp'], w: .6, d: .6, cost: { holz: 1, stein: 1 } },
  // Gestaltung: stellen Bewohner aus eigenem Antrieb auf
  springbrunnen: { n: 'Springbrunnen', deco: 1, age: 2, m: ['fountain'], w: 4, d: 4, cost: { quader: 12, stein: 6 } },
  pavillon: { n: 'Pavillon', deco: 1, age: 3, m: ['pavilion'], w: 4.6, d: 4.6, cost: { bretter: 12, quader: 6 } },
  blumenbogen: { n: 'Blumenbogen', deco: 1, age: 1, m: ['arch'], w: 2.6, d: .7, cost: { holz: 3 } },
  blumenkuebel: { n: 'Blumenkübel', deco: 1, age: 1, m: ['planter', 'kuebel_r', 'kuebel_z', 'kuebel_b'], w: .9, d: .9, cost: { stein: 1 } },
  baumkuebel: { n: 'Baum im Kasten', deco: 1, age: 2, m: ['baumkasten'], w: 1.3, d: 1.3, cost: { bretter: 2, holz: 1 } },
  rundbeet: { n: 'Rundbeet', deco: 1, age: 1, m: ['rundbeet'], w: 2.4, d: 2.4, cost: { stein: 3 } },
  ampelpfosten: { n: 'Blumenampel', deco: 1, age: 1, m: ['ampelpfosten'], w: 1.2, d: .6, cost: { holz: 2 } },
  wegweiser: { n: 'Wegweiser', deco: 1, age: 1, m: ['wegweiser'], w: 1, d: .6, cost: { holz: 2 } },
  vogelbad: { n: 'Vogeltränke', deco: 1, age: 2, m: ['vogelbad'], w: .9, d: .9, cost: { stein: 2 } },
  hecke: { n: 'Hecke', deco: 1, age: 1, m: ['hedge'], w: 2.2, d: .7, cost: { holz: 1 } },
  fahne: { n: 'Dorffahne', deco: 1, age: 1, m: ['banner'], w: .8, d: .6, cost: { holz: 2, leder: 1 } },
  parkbank: { n: 'Parkbank', deco: 1, age: 1, m: ['dec_bench'], w: 1.4, d: .7, cost: { holz: 2 } },
  beet: { n: 'Blumenbeet', deco: 1, age: 1, m: ['dec_flower'], w: 2, d: .6, cost: { stein: 1 } },
  kraemer: { n: 'Krämerladen', age: 2, m: ['l_kraemer', 'l_kraemer2'], mod: 1, laden: 1, w: 5.6, d: 5, job: 'laden', cost: { balken: 5, bretter: 9, ziegel: 6, stein: 8 } },
  waren: { n: 'Warenladen', age: 2, m: ['l_waren', 'l_waren2'], mod: 1, laden: 1, w: 5.6, d: 5, job: 'laden', cost: { balken: 5, bretter: 10, ziegel: 6, stein: 8 } },
  blumen: { n: 'Blumenladen', age: 3, m: ['l_blumen', 'l_blumen2'], mod: 1, laden: 1, w: 5.6, d: 5, job: 'laden', cost: { balken: 5, bretter: 9, ziegel: 6, glas: 2, stein: 8 } },
  mast: { n: 'Strommast', deco: 1, age: 5, m: ['mast'], w: .5, d: .5, cost: { holz: 2, eisen: 1 } },
  hydrant: { n: 'Hydrant', deco: 1, age: 4, m: ['hydrant'], w: .5, d: .5, cost: { eisen: 2 } },
  raeucher: { n: 'Räucherhaus', age: 1, m: ['smoker'], w: 6.4, d: 5.0, job: 'koch', wp: [-2.2, 0.65], cost: { holz: 12, stein: 15  } },
  saegewerk: { n: 'Sägewerk', age: 1, m: ['sawmill'], w: 8.2, d: 6.6, job: 'saeger', wp: [-1.2, 1.15], cost: { holz: 27, stein: 9  } },
  steinmetz: { n: 'Steinmetzhütte', age: 2, m: ['mason'], w: 6.6, d: 5.2, job: 'metz', wp: [1.7, 1.45], cost: { holz: 18, stein: 24  } },
  baeckerei: { n: 'Bäckerei', age: 2, m: ['bakery'], w: 7.6, d: 5.4, job: 'baecker', wp: [-2.4, -0.6], cost: { balken: 6, bretter: 9, ziegel: 7, stein: 14 } },
  schmelze: { n: 'Schmelzhütte', age: 3, m: ['smelter'], w: 6.2, d: 5.2, job: 'schmelzer', wp: [0.4, 1.6], cost: { bretter: 12, quader: 27, stein: 15  } },
  zimmerei: { n: 'Zimmerei', age: 1, m: ['carpenter'], w: 7.8, d: 5.6, job: 'zimmer', wp: [-2.1, 0.65], cost: { holz: 18, stein: 4 } },
  ziegelei: { n: 'Ziegelei', age: 2, m: ['brickworks'], w: 8.2, d: 6.2, job: 'ziegler', wp: [1.6, 1.15], cost: { holz: 14, stein: 18 } },
  glashuette: { n: 'Glashütte', age: 3, m: ['glassworks'], w: 7.6, d: 5.6, job: 'glaser', wp: [-3.2, -0.25], cost: { balken: 8, ziegel: 8, stein: 9, quader: 14 } },
  tischlerei: { n: 'Tischlerei', age: 2, m: ['joinery'], w: 7.6, d: 5.6, job: 'tischler', wp: [-2.1, 0.65], cost: { balken: 10, bretter: 12, stein: 12 } },
  bahnhof: { n: 'Bahnhof', age: 4, m: ['station'], w: 12.4, d: 6.2, cost: { balken: 10, bretter: 18, ziegel: 10, glas: 6, quader: 31, eisen: 12 } },
  viehhof: { n: 'Viehhof', age: 1, m: ['pasture'], w: 12, d: 9, job: 'vieh', cost: { holz: 24 } },
  stall: { n: 'Pferdestall', age: 2, m: ['stable'], w: 8, d: 5.4, job: 'stall', cost: { balken: 12, bretter: 14, stein: 9 } },
  waffenkammer: { n: 'Waffenkammer', age: 2, m: ['armory'], w: 6, d: 5.2, cost: { bretter: 12, stein: 27 } },
  wohnblock: { n: 'Wohnblock', age: 5, m: ['flats_a', 'flats_b'], w: 9.6, d: 7.6, beds: 14, cost: { quader: 38, bretter: 10, glas: 8, eisen: 12 } },
  villa: { n: 'Modernes Haus', age: 5, m: ['villa_a', 'villa_b'], w: 8.2, d: 6.2, beds: 8, cost: { quader: 22, balken: 6, bretter: 12, glas: 6, eisen: 6 } },
  hochhaus: { n: 'Hochhaus', age: 5, m: ['tower'], w: 9.8, d: 9.4, beds: 34, cost: { quader: 72, bretter: 14, glas: 18, eisen: 40 } },
  supermarkt: { n: 'Supermarkt', age: 5, m: ['market2'], w: 11.6, d: 9.4, cap: 240, cost: { quader: 32, bretter: 8, glas: 8, eisen: 18 } },
  klinik: { n: 'Krankenhaus', age: 5, m: ['clinic'], w: 11.6, d: 7.8, job: 'arzt', cost: { quader: 42, bretter: 10, glas: 8, eisen: 18 } },
  rathaus: { n: 'Rathaus', age: 5, m: ['office'], w: 10.6, d: 8, cost: { quader: 46, bretter: 10, glas: 10, eisen: 20 } },
  kraftwerk: { n: 'Kraftwerk', age: 5, m: ['factory'], w: 13.2, d: 8.6, job: 'technik', cost: { quader: 48, eisen: 30 } },
  windrad: { n: 'Windrad', age: 5, m: ['turbine'], w: 2.6, d: 2.6, cost: { eisen: 18, stein: 9 } },
  gasthaus: { n: 'Gasthaus', age: 2, m: ['inn', 'cafe'], mod: 1, w: 8, d: 6, job: 'wirt', cost: { balken: 8, bretter: 11, ziegel: 5, stein: 10, quader: 5 } },
  kaserne: { n: 'Kaserne', age: 1, m: ['barracks', 'barracks2'], mod: 1, w: 9.6, d: 6.2, job: 'soldat', cost: { holz: 27, stein: 15 } },
  wachturm: { n: 'Wachturm', age: 1, m: ['wtower', 'wtower2'], mod: 1, w: 3.2, d: 3.2, cost: { holz: 15, stein: 6 } },
  forsthof: { n: 'Forstbetrieb', age: 5, m: ['lumberyard'], w: 11, d: 7.4, job: 'forst', cost: { quader: 18, bretter: 24, eisen: 8 } },
  steinwerk: { n: 'Steinwerk', age: 5, m: ['quarryhq'], w: 11, d: 7.4, job: 'bruch', cost: { quader: 24, eisen: 16 } },
  agrarhof: { n: 'Agrarbetrieb', age: 5, m: ['agrar'], w: 11.6, d: 7.6, job: 'agrar', cost: { quader: 18, bretter: 24, eisen: 10 } },
  wasserwerk: { n: 'Wasserwerk', age: 5, m: ['waterworks'], w: 8.6, d: 6.4, job: 'versorg', cost: { quader: 24, eisen: 14 } },
  polizei: { n: 'Polizei', age: 5, m: ['police'], w: 10.4, d: 7.2, job: 'polizist', cost: { quader: 30, bretter: 9, eisen: 12 } },
  feuerwehr: { n: 'Feuerwehr', age: 5, m: ['firestation'], w: 11.4, d: 7.6, job: 'feuerw', cost: { quader: 33, bretter: 9, eisen: 14 } },
  haltestelle: { n: 'Bushaltestelle', age: 5, m: ['busstop'], w: 3, d: 1.5, cost: { eisen: 3, quader: 3 } },
  tankstelle: { n: 'Tankstelle', age: 5, m: ['fuel'], w: 10.4, d: 8.2, cost: { quader: 21, eisen: 14 } },
  flugplatz: { n: 'Flugplatz', age: 5, m: ['airport'], w: 86, d: 24, cost: { quader: 90, eisen: 45, bretter: 15 } },
  denkmal: { n: 'Mahnmal', deco: 1, age: 4, m: ['statue'], w: 2.8, d: 2.8, cost: { quader: 10 } },
  statue: { n: 'Goldstatue', age: 1, m: ['statue'], w: 2.2, d: 2.2, cost: { stein: 24 } }
};
// Beruf: Name, Talent, Tätigkeit
export const JOBS = {
  sammeln: ['Sammler', 'natur'], jagen: ['Jäger', 'jagd'], fischen: ['Fischer', 'natur'], holz: ['Holzfäller', 'kraft'], stein: ['Steinbrecher', 'kraft'], kohle: ['Bergmann', 'kraft'],
  wasser: ['Wasserträger', 'kraft'], bauen: ['Baumeister', 'handwerk'], farm: ['Bauer', 'natur'], schmied: ['Schmied', 'handwerk'], schneider: ['Schneider', 'handwerk'], handel: ['Händler', 'klug'], lehrer: ['Lehrer', 'klug'],
  saeger: ['Säger', 'handwerk'], metz: ['Steinmetz', 'handwerk'], zimmer: ['Zimmermann', 'handwerk'], ziegler: ['Ziegler', 'handwerk'], glaser: ['Glasbläser', 'handwerk'], tischler: ['Tischler', 'handwerk'], koch: ['Räucherer', 'natur'], baecker: ['Bäcker', 'handwerk'], schmelzer: ['Schmelzer', 'kraft'], stall: ['Pferdepfleger', 'natur'], technik: ['Techniker', 'klug'], arzt: ['Arzt', 'klug'], soldat: ['Soldat', 'kraft'], forst: ['Forstarbeiter', 'natur'], bruch: ['Maschinist im Steinwerk', 'kraft'], agrar: ['Landwirt', 'natur'], versorg: ['Wasserwerker', 'klug'], laden: ['Verkäufer', 'charme'], buero: ['Angestellter', 'klug'], wirt: ['Wirt', 'charme'], polizist: ['Polizist', 'klug'], feuerw: ['Feuerwehrmann', 'kraft']
};
export const JOBF = { sammeln: 'Sammlerin', jagen: 'Jägerin', fischen: 'Fischerin', holz: 'Holzfällerin', stein: 'Steinbrecherin', kohle: 'Bergfrau', wasser: 'Wasserträgerin', bauen: 'Baumeisterin', farm: 'Bäuerin', schmied: 'Schmiedin', schneider: 'Schneiderin', handel: 'Händlerin', lehrer: 'Lehrerin', saeger: 'Sägerin', metz: 'Steinmetzin', zimmer: 'Zimmerin', ziegler: 'Zieglerin', glaser: 'Glasbläserin', tischler: 'Tischlerin', koch: 'Räucherin', baecker: 'Bäckerin', schmelzer: 'Schmelzerin', stall: 'Pferdepflegerin', technik: 'Technikerin', arzt: 'Ärztin', soldat: 'Soldatin', forst: 'Forstarbeiterin', bruch: 'Maschinistin im Steinwerk', agrar: 'Landwirtin', versorg: 'Wasserwerkerin', laden: 'Verkäuferin', buero: 'Angestellte', wirt: 'Wirtin', polizist: 'Polizistin', feuerw: 'Feuerwehrfrau' };
export const TAL = { kraft: 'Kraft', natur: 'Naturgespür', jagd: 'Jagdgeschick', handwerk: 'Handwerk', klug: 'Klugheit', charme: 'Ausstrahlung' };
export const TRAITS = { mut: ['mutig', 'ängstlich'], fleiss: ['fleißig', 'faul'], gier: ['gierig', 'bescheiden'], hilfe: ['hilfsbereit', 'eigensinnig'], froh: ['fröhlich', 'mürrisch'] };
export const NM = 'Arvid,Bero,Conrad,Darian,Edgar,Falk,Gero,Hanno,Ivo,Jaro,Kuno,Leif,Milan,Nils,Odo,Piet,Quirin,Ragnar,Silas,Tamo,Ulf,Veit,Wim,Yaro,Zeno,Anton,Bruno,Emil,Finn,Gustav,Henrik,Jonas,Karl,Lasse,Magnus,Oskar,Rune,Theo,Valentin,Willem'.split(',');
export const NF = 'Alva,Berta,Clara,Dora,Edda,Frida,Greta,Hanna,Ida,Jette,Kira,Lina,Mila,Nora,Oda,Pia,Runa,Svea,Tilda,Ulla,Vera,Wilma,Yara,Zoe,Anna,Birte,Elsa,Fenja,Gesa,Hedda,Ilse,Juna,Karla,Lotte,Marta,Nele,Rieke,Stina,Thea,Wanda'.split(',');
export const FAM = 'Birkner,Moosbach,Steinert,Falkner,Eichholz,Bachmann,Rotwald,Hügel,Lindner,Kiesel,Wolfram,Sommer,Winterfeld,Aschauer,Dornbusch,Feldmann,Grauwind,Hirschau,Laubach,Morgenrot'.split(',');
export const VN = [['Birken', 'Moos', 'Stein', 'Eichen', 'Hirsch', 'Falken', 'Sonnen', 'Wolfs', 'Linden', 'Apfel', 'Nebel', 'Gold', 'Silber', 'Raben', 'Fuchs'], ['dorf', 'heim', 'bach', 'furt', 'hain', 'tal', 'berg', 'au', 'feld', 'wiek']];
export const VC = ['#c4473c', '#3f78b8', '#d9a53a', '#5f8f4a', '#8a5aa8', '#d07a3a', '#3f9a94'];
