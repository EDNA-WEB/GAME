# Úloha: hlavná postava Edward – vzhľad, pohyb, mimika, hlas

Cieľ: Edward má pôsobiť ako skutočný malý chlapec z realistickej hry, nie ako figurína. Musí ostať rozpoznateľný: malý, chudý, tmavé kučeravé vlasy, béžovo-tyrkysové tričko, rifle.
**Urob všetky 4 časti naraz** vo vetve `codex/hrdina` a otvor jeden pull request. Každú časť daj ako samostatný commit, aby sa dala vrátiť, keby sa niečo pokazilo.

## Kde čo je
- Model, textúry a kosti: `tools/build/char.py`, `face.py`, `faceb.py`, scéna `tools/blend/char.blend` (Blender `bpy`), výsledok `game/a/scene.json`. Export: `tools/build/export6.py`.
- Textúry: `game/a/t_skin*.jpg`, `t_shirt*.jpg`, `t_pants*.jpg`, `t_hair.png`, `t_eye.png`.
- V hre (`game/game.js`): `const BOY`, `defs.skin / shirt / pants / hair / eyes`, funkcia `mat()`, `applyPose`, `sample`, `clips`, `moreFace()` (mimika), sekcie „nahrané pohyby, živá mimika, pery podľa hlasu" a „hrdina: rozprávanie rukami".
- Pohyby: `tools/build/anim.py`, `mocap.py` (nahrávky z mocap.cs.cmu.edu), ukážka exportu jedného pohybu `expj.py`.
- Hlasy: `tools/build/tts7.py` (Kokoro, hrdina = `kid`), `mkvox.py`, výsledok `game/a/voice.json`.
- Skripty používajú cestu `/home/claude/g/`. Najprv ju nahraď cestou k repu.

## Čo sa nesmie pokaziť
- Kosti (63 kusov, názvy aj poradie), názvy častí modelu (`skin, teeth, lashes, eyes, shirt, pants, hair, socks, shoes`) a 5 tvarov tváre. Používajú ich všetky pohyby, scény, mokré nohavice, škrabance, oblečenie aj zbrane v ruke.
- Ostatné postavy: časť chlapcov používa rovnaký základ. Skontroluj aspoň Kelka, partiu a mamu.
- Výkon: hrdina najviac 90 000 trojuholníkov spolu s vlasmi, textúry do 2048. Drahé efekty len pri kvalite High. Pri `LITE` všetko po starom.
- Pravidlá z `AGENTS.md`. Postava je dieťa: vždy oblečená, dôstojná, bez krvi.
- Funkciu `mat()` upravuj čo najmenej. Claude v nej robí prostredie.

## 1. Vzhľad
- [ ] Pokožka: jemné póry a drsnosť podľa miesta (nos a čelo lesklejšie), červenšie líca, nos, uši a prsty, presvitanie svetla v ušiach.
- [ ] Oči: vlhký lesk, tieň od viečka, hĺbka dúhovky, slzný kútik. Pohľad nesmie byť prázdny.
- [ ] Vlasy: menej „drôtené", mäkší okraj, viac prameňov, prirodzená línia na čele, bez blikania pri pohybe.
- [ ] Oblečenie: skutočná štruktúra látky, švy, záhyby v lakťoch, kolenách a páse, opotrebenie. **Známa chyba: vzor na pravom rukáve je kockatý** (vidno zozadu). Rifle sú rozmazané, chýba im väzba a prešitie.
- [ ] Mäkký tieň pod nohami, aby nevyzeral, že sa vznáša.

## 2. Pohyb
- [ ] Plynulý rozbeh, zastavenie a otočenie na mieste. Nohy sa nesmú kĺzať po zemi.
- [ ] Chodidlá sa prispôsobia schodom a nerovnostiam.
- [ ] Státie: dýchanie, prenášanie váhy, obzeranie sa. Hlava a oči sledujú blízkeho človeka alebo vec, ktorú možno použiť.
- [ ] Chôdza podľa nálady: bežná, ustráchaná (partia nablízku), unavená (málo výdrže), pyšná (veľký rešpekt).
- [ ] Ovládanie musí ostať rovnako rýchle. Animácia nesmie brzdiť reakciu na kláves.

## 3. Mimika
- [ ] Emócie cez funkciu, napr. `mood(postava, 'fear', 0.7)`: strach, hnev, smútok, irónia, bolesť, radosť, prekvapenie. Plynulé prechody, mierna nesúmernosť.
- [ ] Žmurkanie podľa situácie, drobné pohyby očí, obočie pri reči.
- [ ] Pery presnejšie podľa hlasu: zatvorené pri M, B, P, zaokrúhlené pri O, U.
- [ ] Použiť aspoň v úvodnom filme, v rozhovoroch a pri strete s partiou.

## 4. Hlas
- [ ] Vyber najlepší hlas a nahraj ním všetky vety hrdinu. Do `docs/hlas/` pridaj krátku ukážku starého a nového hlasu (tie isté 4 vety: pokojná, vystrašená, nahnevaná, ironická). Ak sa hlas nedá vytvoriť (chýba model alebo internet), starý nechaj a napíš to.
- [ ] Hlas má znieť ako chlapec okolo 11 rokov, nie ako zrýchlený dospelý. Má mať prirodzené pauzy a dych.
- [ ] Len modely s licenciou na komerčné použitie. Zapísať do `CREDITS.md`. Nenapodobňovať hlas skutočného človeka.
- [ ] Texty viet sa nesmú zmeniť ani o písmeno. `voice.json` musí ostať pod 50 MB.

## Hotové je, keď
1. Prejde `npm test`.
2. V pull requeste sú obrázky **pred a po** z hry pri kvalite High: tvár zblízka, celá postava spredu aj zozadu, chôdza, tvár pri strachu a hneve. Fotiť v obývačke, na ulici cez deň a v noci.
3. Je tam napísané, čo sa neoverilo.
