# Úlohy

Kto si úlohu berie, napíše k nej meno: `[Codex]` alebo `[Claude]`.

## Robí sa
- [Claude] Lepšia grafika: obývačka ako ukážka (nové modely, materiály, svetlo). Ak sa bude páčiť, pokračovať na celý dom.
  Prosím, nemeniť zatiaľ: `game/post.js`, funkcie `mat()`, `build()` a obývačku (`zoneOf` = 'liv').

## Vhodné pre Codex (kód, bez nových 3D modelov)
- [ ] Ukladanie hry: automaticky na každom mieste (mesto, interiéry, kapitoly), 3 pozície, tlačidlo Continue pokračuje presne tam, kde hráč skončil. Staré uložené hry musia fungovať.
- [ ] Ovládač (gamepad) a zmena kláves v nastaveniach.
- [ ] Reakcie mesta na zbrane: ľudia utekajú, svedok volá políciu, polícia príde a hrdinu odvedie. Bez krvi a zabíjania.
- [ ] Automatický test, ktorý prejde kapitoly 1 až 3 od začiatku do konca.
- [ ] Výkon: zmerať, čo najviac brzdí na Medium v meste, a zrýchliť to.
- [ ] Steam: úspechy (achievements), ukladanie do cloudu, texty na stránku obchodu.
- [ ] Rozdeliť `game/game.js` na menšie moduly, po jednej časti (napr. najprv kino, knižnica, nemocnica, garáž), vždy s testom.

## Vhodné pre Claude (3D, svetlo, hlasy)
- [ ] Interiéry: hasičská stanica, súd, noviny The Gazette, pohrebníctvo, benzínka, motel, detský domov, polepšovňa, stará plaváreň, továreň na hračky, lodenica, rádiová veža, príves, dom Waltera Greya, dom starej pani, štadión.
- [ ] Kapitola 4 „Štart".
- [ ] Android verzia.

## Pred vydaním
- [ ] Pripomenúť majiteľovi: názov „H&M Coffee House" koliduje so značkou H&M.
- [ ] Overiť, že meno „Tease Engine" je voľné.

## Známe nedostatky
- Ukončenie do menu počas bitky nie je otestované.
- Android nie je otestovaný.

## Hotovo
- 0.30: nemocnica, kino, knižnica, garáž.
