import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep129/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Vendredi treize : peut-on y échapper ? Chaque année a douze mois, donc douze dates avec un treize. L'inspecteur veut savoir : existe-t-il des années sans aucun vendredi treize ? Pense à tous les calendriers possibles. Réponse A : oui, c'est fréquent. Réponse B : oui, mais c'est très rare. Réponse C : non, jamais.", '03_reponse': "Réponse : C, jamais ! Les mois ne commencent pas tous le même jour de la semaine. Et sur les douze mois d'une année, le premier du mois tombe au moins une fois sur chacun des sept jours. Donc le treize aussi, y compris un vendredi ! Chaque année a entre un et trois vendredis treize. En deux mille vingt-sept, il n'y en a qu'un : au mois d'août. Enregistre cette énigme pour la refaire plus tard."}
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
