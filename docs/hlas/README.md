# Edwardov hlas

Obe verzie používajú rovnaké anglické repliky. Súbory sú priamo z pôvodného a nového balíka.

| Nálada | Replika | Pôvodný hlas | Nový hlas |
|---|---|---|---|
| Pokoj | A club of one. We could be twins. | [MP3](1-before.mp3) | [MP3](1-after.mp3) |
| Strach | Please... just let me go home. | [MP3](2-before.mp3) | [MP3](2-after.mp3) |
| Hnev | Leave me alone! | [MP3](3-before.mp3) | [MP3](3-after.mp3) |
| Irónia | Great. I locked myself in. Genius. | [MP3](4-before.mp3) | [MP3](4-after.mp3) |

Skript `tools/build/edward_voice.py` používa ako vstup priečinok s modelom a hlasmi Kokoro. V tom priečinku si ukladá aj medzivýsledky. Pri zmene parametrov použi nový priečinok. Každá nová nahrávka v balíku má za dĺžkou a MP3 aj zoznam začiatkov a koncov vybraných hlások v milisekundách.
