import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Un milliard de secondes : combien d'années ? L'inspecteur a un défi pour toi. Imagine un compteur qui avance d'une seconde à la fois. Quand il affiche un million, combien de jours ont passé ? Une semaine ? Un mois ? Et quand il affiche un milliard, combien d'années ? Une seule ? Dix ? Attention, ton instinct va te piéger. Alors, c'est combien ?", '03_reponse': "La réponse : onze jours, puis presque trente-deux ans ! Un jour, c'est quatre-vingt-six mille quatre cents secondes. Donc un million de secondes : onze jours et demi. Mais un milliard, c'est mille fois plus : plus de onze mille jours, soit presque trente-deux ans ! Et mille milliards de secondes ? Plus de trente et un mille ans. Mille fois plus, ce n'est pas un peu plus ! Enregistre cette énigme pour la refaire plus tard."}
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
