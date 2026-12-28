import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep128/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Ta liberté dépend d'une bille blanche ! Tu es prisonnier, avec cinquante billes blanches, cinquante billes noires, et deux urnes. Tu répartis les billes comme tu veux, mais aucune urne ne reste vide. Puis le gardien choisit une urne au hasard, et tu y pioches une bille, les yeux bandés. Blanche : tu es libre. Comment répartir tes billes ? Moitié-moitié, toutes les blanches ensemble, ou une seule blanche dans une urne ?", '03_reponse': "Réponse : une seule blanche, seule dans la première urne ! Si le gardien choisit celle-là, tu es libre à coup sûr. Sinon, il reste quarante-neuf blanches sur quatre-vingt-dix-neuf billes : presque une chance sur deux. Au total : environ soixante-quinze pour cent de chances, au lieu de cinquante ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
