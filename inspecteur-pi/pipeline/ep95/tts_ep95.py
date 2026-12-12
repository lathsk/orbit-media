import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Recule : verras-tu enfin tes pieds ? L'inspecteur mesure un mètre quatre-vingts, chapeau compris. Devant lui, un petit miroir accroché au mur. Il voit son chapeau, son visage, son manteau, mais pas ses chaussures ! Alors il recule d'un pas. Puis de trois. Puis de dix. Est-ce que ça peut marcher ? Et quelle taille doit faire le miroir, au minimum, pour qu'il se voie en entier ?", '03_reponse': "La réponse : reculer ne change rien ! La lumière part de tes chaussures, rebondit sur le miroir, et arrive dans tes yeux, avec le même angle. Elle touche donc le miroir à mi-hauteur entre le sol et tes yeux. À un mètre, ou à dix ! Pour le haut du chapeau, c'est pareil : à mi-chemin entre tes yeux et ta tête. Entre ces deux points : la moitié de ta taille. Ici, quatre-vingt-dix centimètres, bien placés. Enregistre cette énigme pour la refaire plus tard."}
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
