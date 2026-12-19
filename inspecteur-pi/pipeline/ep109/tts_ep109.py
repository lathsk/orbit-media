import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep109/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Dix marches : combien de façons de monter ? L'inspecteur monte un escalier de dix marches. À chaque pas, il monte une ou deux marches. De combien de façons différentes peut-il arriver en haut ? A : vingt. B : cinquante-cinq. C : quatre-vingt-neuf. Laquelle ?", '03_reponse': "Quatre-vingt-neuf ! Réponse C. Une marche : une seule façon. Deux marches : deux façons. Trois marches : trois façons. Le dernier pas fait une ou deux marches, donc on additionne les deux cas d'avant. Cinq, huit, treize, vingt-et-un, trente-quatre, cinquante-cinq, et enfin quatre-vingt-neuf pour dix marches ! C'est la suite de Fibonacci. Enregistre cette énigme pour la refaire plus tard."}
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
