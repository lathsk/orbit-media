import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep105/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Coupe ce ruban : combien de morceaux ? L'inspecteur prend une longue bande de papier. Il fait un demi-tour à un bout, puis il colle les deux bouts ensemble. Ça fait une boucle un peu tordue. Ensuite, il prend des ciseaux, et il coupe tout le long, en plein milieu, jusqu'à revenir au départ. À ton avis, qu'est-ce qu'il obtient ? Deux boucles séparées, ou une seule boucle ?", '03_reponse': "Une seule boucle ! Elle est juste deux fois plus longue. Pourquoi ? À cause du demi-tour. Au collage, la moitié du haut se raccorde à la moitié du bas. Tu suis la moitié du haut, tu fais un tour, et tu te retrouves sur celle du bas. Les deux moitiés n'en font qu'une ! Essaie ce soir avec une feuille. Enregistre cette énigme pour la refaire plus tard."}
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
