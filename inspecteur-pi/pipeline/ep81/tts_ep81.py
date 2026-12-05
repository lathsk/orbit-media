import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Quel triangle est le plus grand ? Piège ! L'inspecteur découpe deux triangles dans du carton. Le premier a des côtés de cinq, cinq et six centimètres. Le second a des côtés de cinq, cinq et huit centimètres. Deux côtés identiques, mais le troisième est bien plus long. Alors, lequel a la plus grande surface ? Le premier, le second, ou aucun des deux ?", '03_reponse': 'La réponse : aucun ! Ils ont exactement la même surface. Pourquoi ? Coupe chaque triangle en deux, par le milieu. Dans le premier, tu obtiens deux petits triangles de côtés trois, quatre et cinq. Dans le second aussi : trois, quatre et cinq ! Ce sont les mêmes morceaux, juste assemblés autrement. Chaque morceau fait six centimètres carrés. Donc douze partout ! Maintenant, enregistre cette énigme pour la refaire plus tard.'}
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
