import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep104/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Cinq pièces d'or, ou une seule ? Choisis bien ! L'inspecteur aligne quatre sacs : cinq pièces, dix pièces, deux pièces, et une seule. Vous jouez chacun votre tour. On prend un sac, mais seulement à un bout de la ligne. Tu commences. Ton but : finir avec plus d'or que lui. Alors, tu prends lequel ? Le sac de cinq, à gauche, ou le sac d'une seule pièce, à droite ?", '03_reponse': "La pièce seule ! Si tu prends les cinq, il prend les dix. Tu finis avec sept, lui avec onze. Perdu ! Si tu prends la pièce seule, il doit choisir entre cinq et deux. Dans les deux cas, les dix sont pour toi. Onze contre sept ! Le secret ? Colorie les places, une sur deux. Tu choisis ta couleur, et il ne peut jamais y toucher. Envoie-la à quelqu'un qui va se tromper."}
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
