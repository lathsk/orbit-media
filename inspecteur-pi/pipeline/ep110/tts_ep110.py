import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep110/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Un cube traverse un cube identique : possible ? L'inspecteur a un cube plein, de dix centimètres de côté. Il veut y percer un trou. Un trou assez grand pour qu'un deuxième cube, identique, le traverse, sans casser le premier. A : impossible. B : oui, avec de la marge. C : oui, mais il casse. Laquelle ?", '03_reponse': "Oui, réponse B ! Et même avec de la marge. Regarde un cube dans l'axe de sa grande diagonale : son ombre est un hexagone régulier. Dans cet hexagone, on peut dessiner un carré un peu plus grand qu'une face du cube. Il suffit de percer le trou dans cette direction. Un cube traverse donc un cube identique, et même un cube six pour cent plus grand ! C'est le cube du prince Rupert. Envoie cette énigme à quelqu'un qui va se tromper."}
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
