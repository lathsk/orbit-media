import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep130/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Une bouteille tombe à l'eau : vite ! Un bateau remonte une rivière. Sous un pont, une bouteille tombe à l'eau. Dix minutes plus tard, le capitaine s'en aperçoit et fait demi-tour, à la même vitesse dans l'eau. Il rattrape la bouteille un kilomètre plus bas que le pont. Tu ne connais pas la vitesse du bateau. Quelle est la vitesse du courant ? A : un kilomètre et demi par heure. B : trois kilomètres par heure. C : six kilomètres par heure.", '03_reponse': "Réponse : B, trois kilomètres par heure ! L'astuce : place-toi dans l'eau. Pour toi, la bouteille ne bouge pas. Le bateau s'éloigne pendant dix minutes, puis revient en dix minutes. Soit vingt minutes en tout. Pendant ce temps, le courant a emporté la bouteille d'un kilomètre. Un kilomètre en vingt minutes, ça fait trois kilomètres par heure ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
