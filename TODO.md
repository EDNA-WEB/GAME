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
- [ ] Kapitola 7: scenár čaká od majiteľa. Kapitola 6 „Small Victories" je hotová (0.58 až 0.61).
- [ ] Android verzia.

## Pred vydaním
- [ ] Pripomenúť majiteľovi: názov „H&M Coffee House" koliduje so značkou H&M.
- [ ] Overiť, že meno „Tease Engine" je voľné.

## Známe nedostatky
- Ukončenie do menu počas bitky nie je otestované.
- Android nie je otestovaný.

## Hotovo
- [Codex] Edward – vzhľad, pohyb, mimika a hlas. [Obrázky](docs/edward/README.md) a [ukážky hlasu](docs/hlas/README.md).
- [Codex] Ukladanie hry do troch pozícií, Continue a podpora starých uložených hier.
- [Claude] 0.34: film na šrotovisku (`FSCR`, `sfStart`): spustí sa raz, keď hrdina príde na dvor vlastným autom. Nočná búrka (`sfWeather`), pršiplášť (`sfCoat`), červená farba z kocky (`Y.paint` v `crane.js`). Nové vety hrdinu nahovorí `tools/build/edward_voice_x.py`.
- [Claude] 0.33: nová premávka v meste (`wtDrive`, `DV`, `TV`), pády po náraze (`heroFall`, `pedFall`), kopnutie do auta, šofér (`drvTick`), policajná naháňačka (`plcTick`), chodci prechádzajú cez cestu, Kelko a Maya striedajú činnosti (`KLP`). Test: `python3 tests/street.py`.
- [Claude] 0.32: oprava New game (vlastné okno namiesto confirm), prehliadka domu s vysvetlivkami v kapitole 1 (`tourTick`, `TORZ`), nové vety v `game/a/voice_x.json`.
- [Claude] 0.31: nová obývačka, tlačidlá pozícií v menu.
- 0.30: nemocnica, kino, knižnica, garáž.

## Tón hry od kapitoly 7 (pokyn majiteľa, 29. 12. 2026)

- Od kapitoly 7 je hra temnejšia a dialógy tiež. Kapitoly 1 až 6 sa nemenia.
- Edward: kratšie vety, menej vtipov, suchá a trpká irónia. Častejšie mlčí. Zoznam ľudí zo skrine sa vracia.
- Dospelí: chladní a pokojní, nie karikatúry. Vyhrážka potichu je horšia ako krik.
- Humor ostáva, ale čierny a zriedkavý, nikdy hneď po ťažkej scéne.
- Obraz a zvuk: viac večera, dažďa a tieňov, menej hudby, viac ticha.
- Stále platí: žiadne krváky, bitie dieťaťa nikdy v zábere, nič sexuálne.
