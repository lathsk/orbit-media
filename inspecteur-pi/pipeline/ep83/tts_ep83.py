import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Laquelle de ces phrases dit vrai ? L'inspecteur lit cinq phrases écrites sur un mur. La première dit : une seule phrase ici est fausse. La deuxième : deux phrases ici sont fausses. La troisième : trois phrases ici sont fausses. La quatrième : quatre phrases ici sont fausses. La cinquième : cinq phrases ici sont fausses. Alors, laquelle dit vrai ?", '03_reponse': "La réponse : la quatrième ! Deux phrases ne peuvent pas dire vrai en même temps, car elles se contredisent. Donc une seule peut être vraie, au maximum. Et si aucune ne l'était, la cinquième dirait vrai : impossible ! Donc une seule est vraie, et quatre sont fausses. Et la quatrième dit exactement ça ! Maintenant, enregistre cette énigme pour la refaire plus tard."}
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
