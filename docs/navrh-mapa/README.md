# Návrh novej mapy (klávesa M)

Hra ju zatiaľ nenačítava. Zapracuje sa až vo verzii s kapitolou 8, po schválení majiteľom (tmavá alebo svetlá farba).

- `mapa.js` – funkčný návrh: približovanie, posúvanie, body, najkratšia cesta, zoznam miest, minimapa (`mini`)
- `mapimg2.py` – vyrobí podklad `map_dark.jpg` a `map_light.jpg` (4400 x 3280)
- `ukazka.py` – vloží návrh do bežiacej hry a urobí obrázky

Pri zapracovaní: podklad presunúť do `game/a/`, nahradiť `mapOpen` + `bigDraw` a kreslenie bodov vo `wtMini`, `M.goal` napojiť na úlohu príbehu, otvoriť mapu aj v interiéroch.
