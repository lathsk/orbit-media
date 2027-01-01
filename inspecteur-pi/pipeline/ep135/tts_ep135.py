import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep135/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Deux cubes pour tous les jours du mois ! L'inspecteur fabrique un calendrier avec deux cubes. Chaque face porte un chiffre. Chaque matin, il tourne les cubes pour afficher la date, de zéro un à trente et un. Quels chiffres doivent figurer sur les deux cubes à la fois ? A : zéro et un. B : un et deux. C : zéro, un et deux.", '03_reponse': "Réponse : C, zéro, un et deux ! Pour onze et vingt-deux, il faut un et deux sur les deux cubes. Pour zéro un jusqu'à zéro neuf, si un seul cube avait le zéro, l'autre devrait porter tous les chiffres de un à neuf : impossible ! Le zéro est donc sur les deux cubes. Ça fait six faces. Il reste six faces pour trois, quatre, cinq, six, sept, huit. Et le neuf ? C'est le six retourné ! Enregistre cette énigme pour la refaire plus tard."}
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
