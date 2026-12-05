import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Ton horloge te cache un piège ! L'inspecteur surveille une horloge toute une journée. La grande aiguille tourne vite. La petite avance lentement. De temps en temps, la grande passe pile sur la petite. En vingt-quatre heures, de minuit à minuit, combien de fois les deux aiguilles se superposent-elles ? Minuit ne compte qu'une seule fois. Alors, combien ?", '03_reponse': "La réponse : vingt-deux fois, et pas vingt-quatre ! Pourquoi ? En douze heures, la grande aiguille fait douze tours. Mais la petite en fait un, dans le même sens. La grande ne la double donc que onze fois. Entre deux rencontres, il s'écoule environ une heure et cinq minutes. Onze fois le jour, onze fois la nuit : vingt-deux ! Maintenant, envoie cette énigme à quelqu'un qui va se tromper."}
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
