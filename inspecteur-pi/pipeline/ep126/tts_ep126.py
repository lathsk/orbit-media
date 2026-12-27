import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep126/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Un bus toutes les dix minutes : attente moyenne ? Il passe en alternance : deux minutes après le précédent, puis dix-huit minutes après, puis deux, puis dix-huit, en boucle. Ça fait dix minutes en moyenne. Tu arrives à l'arrêt à un moment au hasard. Combien de temps tu attends, en moyenne ? Cinq minutes, huit minutes, ou dix minutes ?", '03_reponse': "Réponse : environ huit minutes ! Sur chaque cycle de vingt minutes, dix-huit sont dans le grand écart. Tu as donc neuf chances sur dix d'arriver pendant l'écart de dix-huit minutes, et tu y attends neuf minutes en moyenne. Dans l'écart de deux minutes, une seule. Au total : zéro virgule neuf fois neuf, plus zéro virgule un fois un, soit huit virgule deux minutes. Plus les bus sont irréguliers, plus tu attends ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
