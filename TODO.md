# Úlohy

Kto si úlohu berie, napíše k nej meno: `[Codex]` alebo `[Claude]`.

## Robí sa
- [Claude] Lepšia grafika: obývačka je hotová (0.31), nasleduje zvyšok domu.
  Prosím, nemeniť zatiaľ: `game/post.js`, funkcie `mat()`, `build()` a vnútro domu.

## Vhodné pre Codex
- [ ] Ovládač (gamepad) a zmena kláves v nastaveniach.
- [ ] Reakcie mesta na zbrane: ľudia utekajú, svedok volá políciu (použiť hotové `plcCall()`), polícia príde a hrdinu odvedie. Bez krvi a zabíjania.
- [ ] Automatický test, ktorý prejde kapitoly 1 až 3 od začiatku do konca.
- [ ] Výkon: zmerať, čo najviac brzdí na Medium v meste, a zrýchliť to.
- [ ] Steam: úspechy (achievements), ukladanie do cloudu, texty na stránku obchodu.
- [ ] Rozdeliť `game/game.js` na menšie moduly, po jednej časti (napr. najprv kino, knižnica, nemocnica, garáž), vždy s testom.

## Vhodné pre Claude (3D, svetlo, hlasy)
- [ ] Interiéry: hasičská stanica, súd, noviny The Gazette, pohrebníctvo, benzínka, motel, detský domov, polepšovňa, stará plaváreň, továreň na hračky, lodenica, rádiová veža, príves, dom Waltera Greya, dom starej pani, štadión.
- [ ] Misia maliar (majiteľ ju plánuje, nadviaže na červenú farbu zo šrotoviska).
- [x] Kapitola 8. Kapitola 7 „Who Is Crazy Here" je hotová (0.62 až 0.64). Hotové v 0.66 (kroky G.c4 119 až 130), záver v 0.67 (130 až 133). Nová trieda (objekt trie) v 0.68.
- [x] Kapitola 9 „Suspicion“ v 0.69 (kroky G.c4 133 až 145): autobus č. 9, útulok, dom pani Millerovej (`PLS.mil`), výbuch, šrotovisko, biela dodávka. Frank a Trevor sa po kapitole 8 neobjavia, Maya je od kroku 145 preč.
- [x] Kapitola 10 „The Usual Suspects“ v 0.70 (kroky G.c4 145 až 158, `ST19`/`GO19`): hrá sa za detektíva Richarda Matthewsa. Stopy `EV19`, výsluchy, nástenka, odtlačky, páska, výpis hovorov. Kapitola 11 začína krokom 159 (Edward otvoril dvere).
- [x] Kapitola 11 „Cat and Mouse“ v 0.71 (kroky G.c4 159 až 168, `C20`, budova s celami `PLS.cel20`): bez vtipov, vážny tón. Kapitola 12 začína krokom 169 (nedeľa ráno, Maya je zachránená).
- [ ] [Claude] Kapitola 10 „Obvyklí podozriví“ (detektív Richard Matthews, 20+ minút), začína na G.c4 = 145.
- [x] [Claude] Nová mapa (M): v hre od 0.66 (tmavá), podklad `game/a/map_dark.jpg`, vyrába ho `tools/build/mapimg2.py`
- [ ] Android verzia.

## Pred vydaním
- [ ] Pripomenúť majiteľovi: názov „H&M Coffee House" koliduje so značkou H&M.
- [ ] Overiť, že meno „Tease Engine" je voľné.

## Známe nedostatky
- Ukončenie do menu počas bitky nie je otestované.
- Android nie je otestovaný.

## Hotovo
- [x] Jedáleň v štýle Edwardovho domu v 0.73 (`mkCaf`, `cafn*.py`, `cafood.py`, `?oldcaf` = stará), jedlo na podnosoch a pulte, para (`steamM`). Ďalej: kotolňa, potom nový model Edwarda (najprv návrh).
- [x] Školská chodba, vstupná hala a schodisko v štýle Edwardovho domu v 0.72 (`mkChod`, `chod*.py`, `?oldchod` = staré). Ďalej: jedáleň, kotolňa.
- [Codex] Edward – vzhľad, pohyb, mimika a hlas. [Obrázky](docs/edward/README.md) a [ukážky hlasu](docs/hlas/README.md).
- [Codex] Ukladanie hry do troch pozícií, Continue a podpora starých uložených hier.
- [Claude] 0.34: film na šrotovisku (`FSCR`, `sfStart`): spustí sa raz, keď hrdina príde na dvor vlastným autom. Nočná búrka (`sfWeather`), pršiplášť (`sfCoat`), červená farba z kocky (`Y.paint` v `crane.js`). Nové vety hrdinu nahovorí `tools/build/edward_voice_x.py`.
- [Claude] 0.33: nová premávka v meste (`wtDrive`, `DV`, `TV`), pády po náraze (`heroFall`, `pedFall`), kopnutie do auta, šofér (`drvTick`), policajná naháňačka (`plcTick`), chodci prechádzajú cez cestu, Kelko a Maya striedajú činnosti (`KLP`). Test: `python3 tests/street.py`.
- [Claude] 0.32: oprava New game (vlastné okno namiesto confirm), prehliadka domu s vysvetlivkami v kapitole 1 (`tourTick`, `TORZ`), nové vety v `game/a/voice_x.json`.
- [Claude] 0.31: nová obývačka, tlačidlá pozícií v menu.
- 0.30: nemocnica, kino, knižnica, garáž.

## Tón hry od kapitoly 7 (pokyn majiteľa, 29. 12. 2026)

- Temnejšia je ATMOSFÉRA. Humor aj rozprávanie ostávajú ako doteraz: Edward hovorí rovnako veľa, je ironický a vtipkuje.
- Atmosféra: viac večera, dažďa, hmly a tieňov, tlmenejšie farby, temnejšia hudba a zvuky, vážnejšie situácie a následky.
- Dialógy sedia k temnejším situáciám, ale nestrácajú vtip.
- Kapitoly 1 až 6 sa nemenia.
- Stále platí: žiadne krváky, bitie dieťaťa nikdy v zábere, nič sexuálne.
