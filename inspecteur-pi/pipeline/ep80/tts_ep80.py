import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Affronter deux fois le champion : bonne idée ? L'inspecteur veut gagner la coupe de tennis. Il joue trois matchs, et doit en gagner deux d'affilée. Deux adversaires : le champion, très fort, et son cousin, un débutant. Il doit les alterner. Soit cousin, champion, cousin. Soit champion, cousin, champion. Jouer deux fois le cousin, ça semble évident, non ? Alors, quel ordre choisir ?", '03_reponse': "La réponse : champion, cousin, champion ! Pourquoi ? Pour en gagner deux d'affilée, le match du milieu est obligatoire. Alors, place le match facile au milieu. Et tu as deux chances contre le champion : une seule victoire suffit. Exemple : tu bats le cousin huit fois sur dix, et le champion deux fois sur dix. Avec le champion au milieu : environ dix-neuf pour cent. Avec le cousin au milieu : presque vingt-neuf pour cent ! Maintenant, envoie cette énigme à quelqu'un qui va se tromper."}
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
