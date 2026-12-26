import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep123/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Deux nombres au hasard, et pi apparaît ! Tu en choisis deux, entiers, au hasard. Quelle est la chance qu'ils n'aient aucun diviseur commun, à part un ? Par exemple, huit et neuf n'en ont aucun. Mais six et neuf partagent le trois. Une chance sur deux ? Trois sur quatre ? Ou un truc avec pi ?", '03_reponse': "Réponse : six divisé par pi au carré, soit soixante et un pour cent ! Pourquoi ? Deux nombres sont pairs tous les deux une fois sur quatre. Donc trois chances sur quatre d'éviter le deux. Pour le trois : huit chances sur neuf. Puis le cinq, le sept, tous les nombres premiers. On multiplie toutes ces chances : on obtient six sur pi au carré ! Pi apparaît dans de simples nombres au hasard. Enregistre cette énigme pour la refaire plus tard."}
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
