import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Ce verre va tromper tes yeux ! L'inspecteur pose un verre sur la table. Il fait quinze centimètres de haut. Son bord fait sept centimètres de large. L'inspecteur entoure le bord avec une ficelle, un seul tour. Puis il la tend à côté du verre. La ficelle est-elle plus courte que le verre, aussi longue, ou plus longue ?", '03_reponse': "La réponse : plus longue ! Et de très loin. Le tour d'un cercle, c'est sa largeur multipliée par pi, environ trois virgule quatorze. Sept fois trois virgule quatorze, cela fait à peu près vingt-deux centimètres. Le verre n'en fait que quinze. La ficelle le dépasse de sept centimètres ! Ton œil voit bien la hauteur, mais il oublie la partie cachée du cercle. Essaie chez toi avec un vrai verre. Et enregistre cette énigme pour la refaire plus tard."}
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
