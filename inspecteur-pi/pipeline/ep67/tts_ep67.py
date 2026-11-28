import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Fin du monde : combien de temps reste-t-il ? Dans un temple, des moines déplacent soixante-quatre disques d'or entre trois piliers. Un seul disque à la fois, un déplacement par seconde. Jamais un grand disque sur un petit. Quand ils auront fini, le monde disparaîtra. Combien d'années leur faut-il ?", '03_reponse': "La réponse : environ cinq cent quatre-vingt-cinq milliards d'années ! Un disque : un déplacement. Deux disques : trois. Trois disques : sept. Quatre : quinze. À chaque disque en plus, on double, et on ajoute un. Avec soixante-quatre disques, il faut plus de dix-huit milliards de milliards de déplacements. À un par seconde, ça fait cinq cent quatre-vingt-cinq milliards d'années. L'univers, lui, n'a que quatorze milliards d'années. Enregistre cette énigme pour la refaire plus tard."}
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
