import tts,soundfile as sf,time
L=[('mom','Dobré ráno, poklad! Raňajky budú o chvíľu.'),('dad','Dobré ráno, konštruktér! Pozri, práve štartuje raketa.'),('kid','Dnes postavím svoju prvú raketu!'),('b1','Hej, raketár! Kam sa ponáhľaš?'),('b2','Chyťte ho!'),('b3','Utekaj domov k mamičke!'),('evka','Vitaj v obchode, čo to bude?')]
for w,t in L:
    a=time.time();x,sr=tts.speak(w,t);sf.write(f'vox/t_{w}.wav',x,sr);print(w,len(x)/sr,sr,time.time()-a)
