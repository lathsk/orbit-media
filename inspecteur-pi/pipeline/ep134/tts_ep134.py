import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep134/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Partie interrompue : comment partager cent euros ? Léa et Marc jouent des manches à pile ou face : le premier à trois manches gagne cent euros. Mais l'inspecteur arrête le jeu : Léa mène deux à un. Comment partager justement les cent euros ? A : cinquante, cinquante. B : soixante-sept pour Léa, trente-trois pour Marc. C : soixante-quinze pour Léa, vingt-cinq pour Marc.", '03_reponse': "Réponse : C, soixante-quinze pour Léa ! L'astuce : imagine deux manches de plus. Il y a quatre cas, tous aussi probables. Léa gagne dans trois d'entre eux. Marc ne gagne que s'il remporte les deux manches. Donc Léa a trois chances sur quatre : soixante-quinze euros pour elle, vingt-cinq pour Marc ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
