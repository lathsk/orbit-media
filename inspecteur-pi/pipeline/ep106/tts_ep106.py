import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep106/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Mille euros d'augmentation, ou deux cent cinquante ? L'inspecteur a reçu deux offres de salaire. Offre A : vingt mille euros par an, et chaque année, le salaire annuel augmente de mille euros. Offre B : dix mille euros pour les six premiers mois, et à chaque semestre, la paie augmente de deux cent cinquante euros. Laquelle rapporte le plus ? La A, ou la B ?", '03_reponse': "La B ! Et elle gagne tous les ans. Première année : l'offre A paie vingt mille. L'offre B paie dix mille, puis dix mille deux cent cinquante. Total : vingt mille deux cent cinquante. Deuxième année : vingt et un mille, contre vingt et un mille deux cent cinquante. Le secret ? Avec la B, chaque semestre paie cinq cents de plus qu'un an avant. Deux semestres, ça fait mille, comme la A. Mais la B a pris de l'avance dès le début. Envoie-la à quelqu'un qui va se tromper."}
for k,t in SEG.items():
    if os.path.exists(f'{OUT}/{k}.wav'): continue
    time.sleep(4)
    body={"contents":[{"parts":[{"text":STYLE+chr(34)+t+chr(34)}]}],
      "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":VOICE}}}}}
    req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
      data=json.dumps(body).encode(),headers={"Content-Type":"application/json","x-goog-api-key":KEY})
    d=None
    for a in range(3):
        try:
            r=json.load(urllib.request.urlopen(req,timeout=150)); d=r['candidates'][0]['content']['parts'][0]['inlineData']['data']; break
        except Exception as e:
            print(k,'retry',a,str(e)[:100]); time.sleep(8)
    if d is None: continue
    pcm=base64.b64decode(d)
    with wave.open(f"{OUT}/{k}.wav","wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    print(k, round(len(pcm)/48000,2),'s')
