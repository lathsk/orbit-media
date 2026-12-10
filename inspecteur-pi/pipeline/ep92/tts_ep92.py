import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Quarante-deux mètres ? L'araignée fait mieux ! Un entrepôt de trente mètres de long, douze de large et douze de haut. L'araignée est au milieu d'un petit mur, à un mètre du plafond. La mouche est sur le mur d'en face, à un mètre du sol. L'araignée ne vole pas : elle marche sur les murs. Quel est son plus court chemin ?", '03_reponse': "La réponse : quarante mètres ! Pas quarante-deux. Tout droit par le plafond : un mètre, puis trente, puis onze. Cela fait quarante-deux. Mais déplie l'entrepôt comme une boîte en carton. Sur le carton à plat, le plus court chemin est une ligne droite. Elle fait un triangle de trente-deux sur vingt-quatre. La diagonale : exactement quarante mètres. L'araignée traverse cinq faces ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
