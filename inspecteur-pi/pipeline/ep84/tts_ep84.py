import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Plus de garçons ou plus de filles ? Dans un village, chaque famille veut un garçon. Alors elle fait des enfants, jusqu'à la naissance d'un garçon. Puis elle s'arrête. Chaque naissance est un garçon ou une fille, une chance sur deux. Après de nombreuses années, que trouve-t-on dans le village ? Plus de garçons, plus de filles, ou autant ?", '03_reponse': "La réponse : autant ! Pourquoi ? Prends mille familles. Mille bébés naissent d'abord : cinq cents garçons, cinq cents filles. Les cinq cents familles de filles continuent : deux cent cinquante garçons, deux cent cinquante filles. Puis cent vingt-cinq et cent vingt-cinq, et ainsi de suite. Au total : mille garçons, et mille filles ! Chaque naissance est un pile ou face, et aucune règle ne change la pièce. Maintenant, envoie cette énigme à quelqu'un qui va se tromper."}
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
