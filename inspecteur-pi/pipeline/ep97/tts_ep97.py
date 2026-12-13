import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "La voiture freine : où va le ballon ? L'inspecteur roule, toutes fenêtres fermées. Derrière lui, un ballon gonflé à l'hélium flotte au bout de sa ficelle. Soudain, un chat traverse ! Il écrase le frein. Son chapeau file vers l'avant, sa loupe aussi, et lui se penche vers le volant. Mais le ballon ? Part-il vers l'avant, reste-t-il droit, ou part-il vers l'arrière ?", '03_reponse': "La réponse : vers l'arrière ! Dans la voiture, il y a de l'air, et l'air a un poids. Quand on freine, il continue d'avancer, et se tasse un peu à l'avant. Devant, l'air pousse donc plus fort que derrière. Le ballon, bien plus léger que l'air, est chassé du côté où ça pousse le moins : vers l'arrière. Une bulle dans une bouteille d'eau fait pareil. Enregistre cette énigme pour la refaire plus tard."}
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
