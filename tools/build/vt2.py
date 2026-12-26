import tts,soundfile as sf
L=[('dad','Dobré ráno, konštruktér! Pozri, práve štartuje raketa.'),('dad','V záhradnom domčeku mám náradie. Kľúč je na poličke, ale upratuj po sebe.'),('fire','Len pokojne, dvere otvoríme bez škody.'),('b1','Hej, raketár! Kam sa ponáhľaš?'),('b1','Daj sem peniaze, inak uvidíš!'),('b3','Utekaj domov k mamičke!'),('kid','Dnes postavím svoju prvú raketu!'),('mom','Dobré ráno, poklad! Raňajky budú o chvíľu.')]
for i,(w,t) in enumerate(L):
    x,sr=tts.speak(w,t);sf.write(f'vox/u{i}_{w}.wav',x,sr)
