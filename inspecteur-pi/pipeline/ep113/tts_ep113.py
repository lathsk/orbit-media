import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep113/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Cette fourmi atteindra-t-elle le bout ? Elle marche sur une corde élastique d'un kilomètre, à un centimètre par seconde. Mais chaque seconde, la corde s'étire d'un kilomètre de plus ! A : jamais. B : oui, un jour. Laquelle ?", '03_reponse': "Réponse B : oui, elle arrive ! Pourtant, la corde s'étire bien plus vite que la fourmi ne marche. Mais en s'étirant, la corde emporte la fourmi avec elle : la part déjà parcourue ne rétrécit jamais. À la première seconde, la fourmi couvre un cent millième de la corde. Puis la moitié de cela, puis un tiers, puis un quart... Cette somme ne s'arrête jamais de grandir : elle finit par atteindre cent pour cent. Mais il faudra un nombre de secondes à plus de quarante-trois mille chiffres ! Enregistre cette énigme pour la refaire plus tard."}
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
