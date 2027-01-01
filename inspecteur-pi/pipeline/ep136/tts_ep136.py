import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep136/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Des livres suspendus dans le vide ! L'inspecteur empile des livres identiques au bord d'une table. Chaque livre dépasse un peu du précédent, sans que la pile tombe. Le livre du haut doit être entièrement au-delà du bord de la table. Combien de livres faut-il au minimum ? A : deux. B : quatre. C : cent.", '03_reponse': "Réponse : B, quatre livres ! L'astuce : on construit en partant du haut. Le livre du haut dépasse d'une demi-longueur. Les deux premiers dépassent d'un quart, puis d'un sixième, puis d'un huitième. Demi, plus quart, plus sixième, plus huitième : ça fait un peu plus que un ! Avec trois livres, ça ne suffit pas. Et avec assez de livres, on peut dépasser autant qu'on veut ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
