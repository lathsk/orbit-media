import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': 'Je devine ton résultat sans calculer ! Choisis un nombre à trois chiffres. Par exemple, quatre cent quatre-vingt-deux. Écris-le deux fois de suite. Tu obtiens un grand nombre à six chiffres. Maintenant, divise-le par sept. Puis par onze. Puis par treize. Ça devrait tomber de travers, non ? Pourtant, ça tombe toujours juste, et tu retrouves ton nombre de départ. Alors, quel est le secret ?', '03_reponse': "La réponse : un nombre caché, mille un ! Écrire ton nombre deux fois, c'est le multiplier par mille un. Regarde : quatre cent quatre-vingt-deux mille, plus quatre cent quatre-vingt-deux. Et mille un, c'est exactement sept, fois onze, fois treize. Tu multiplies par mille un, puis tu divises par mille un. Tout s'annule ! Il ne reste que ton nombre. Enregistre cette énigme pour la refaire plus tard."}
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
