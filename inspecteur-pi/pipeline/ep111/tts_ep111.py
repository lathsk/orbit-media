import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep111/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Ce pari te rend riche, ou pas ? L'inspecteur te donne cent euros, et lance une pièce. Pile : ton argent augmente de cinquante pour cent. Face : il baisse de quarante pour cent. Tu remets tout en jeu, cent fois de suite. A : tu deviens riche. B : tu perds presque toujours. C : ça s'équilibre. Laquelle ?", '03_reponse': "Réponse B ! Regarde : un pile et un face, dans n'importe quel ordre, font cent, cent cinquante, puis quatre-vingt-dix. Car un virgule cinq fois zéro virgule six égale zéro virgule neuf. Chaque paire pile-face te coûte dix pour cent ! Après cent lancers, quatre-vingt-six joueurs sur cent ont moins que leur départ. Pourtant, en moyenne, ce pari rapporte. Mais cette moyenne vient de quelques joueurs très chanceux. Enregistre cette énigme pour la refaire plus tard."}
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
