import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep102/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Un bâton cassé, un triangle ? Tu prends un bâton d'un mètre. L'inspecteur le casse en deux endroits, au hasard. Trois morceaux ! Avec eux, il essaie de fermer un triangle. Mais si un morceau est trop long, les deux autres ne se rejoignent jamais. Alors, quelle est la chance de réussir ? Une sur deux, une sur trois, ou une sur quatre ?", '03_reponse': "Une sur quatre ! Seulement vingt-cinq pour cent. Pour réussir, aucun morceau ne doit dépasser la moitié : cinquante centimètres. Chaque paire de cassures est un point dans un carré. Les bonnes forment deux petits triangles. Ensemble, un quart du carré. Trois morceaux de bois, et un triangle seulement une fois sur quatre ! Envoie-la à quelqu'un qui va se tromper."}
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
