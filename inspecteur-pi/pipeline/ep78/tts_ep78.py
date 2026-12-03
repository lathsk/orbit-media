import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Une pizza ou deux ? Tu vas perdre ! Au restaurant, l'inspecteur a très faim. Pour le même prix, il a le choix. Une grande pizza de trente centimètres de large. Ou deux petites, de vingt centimètres chacune. Même pâte, même épaisseur. Vingt plus vingt, quarante : c'est plus que trente, non ? Alors, quel choix donne le plus à manger ?", '03_reponse': "La réponse : la grande, toute seule ! Pourquoi ? Une pizza, ce n'est pas une largeur, c'est une surface. Et la surface suit le carré de la largeur. Trente fois trente : neuf cents. Vingt fois vingt : quatre cents. Les deux petites font huit cents seulement. Neuf cents contre huit cents : la grande gagne ! Elle donne douze virgule cinq pour cent de pizza en plus. Envoie-la à quelqu'un qui va se tromper."}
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
