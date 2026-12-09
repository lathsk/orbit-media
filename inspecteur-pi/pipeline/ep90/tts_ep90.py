import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Trop de garçons ! Dans quel hôpital ? L'inspecteur surveille deux maternités. Dans la petite, quinze naissances par jour. Dans la grande, quarante-cinq. Chaque bébé : une chance sur deux d'être un garçon. Il coche les jours avec plus de soixante pour cent de garçons. Au bout d'un an, qui a le plus de jours cochés ? La petite, la grande, ou à peu près pareil ?", '03_reponse': "La réponse : la petite ! Et de très loin. La petite : environ cinquante-cinq jours par an. La grande : environ vingt-cinq seulement. Pourquoi ? Avec peu de naissances, le hasard secoue très fort. Avec beaucoup, ça s'équilibre. Avec dix pièces, tirer sept piles, ça arrive. Avec mille pièces, sept cents piles : jamais ! Maintenant, envoie cette énigme à quelqu'un qui va se tromper."}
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
