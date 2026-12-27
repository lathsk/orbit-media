import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep125/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': 'Sur cette table ronde, tu gagnes toujours ! Deux joueurs posent à tour de rôle une pièce identique, sans toucher les autres, ni dépasser du bord. Le premier qui ne peut plus en poser a perdu. Tu commences. Où poses-tu ta première pièce ? Au centre, sur le bord, ou au hasard ?', '03_reponse': "Réponse : au centre ! Ta première pièce va pile au milieu. Ensuite, à chaque tour, tu poses ta pièce juste en face de celle de l'adversaire, de l'autre côté du centre. Pourquoi ça marche ? Si ton adversaire a trouvé une place, la place symétrique est forcément libre. Tu as donc toujours un coup à jouer, et c'est lui qui sera bloqué le premier ! Enregistre cette énigme pour la refaire plus tard."}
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
