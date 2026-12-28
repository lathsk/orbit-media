import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep127/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Trois neuf : le plus grand nombre possible ? Tu as le droit d'écrire le chiffre neuf trois fois, pas une de plus. Tu peux les coller, comme neuf cent quatre-vingt-dix-neuf. Ou utiliser les exposants : neuf exposant neuf, c'est neuf multiplié par lui-même, neuf fois. Quel est le plus grand nombre que tu peux fabriquer ? Neuf cent quatre-vingt-dix-neuf, neuf exposant quatre-vingt-dix-neuf, ou neuf exposant neuf exposant neuf ?", '03_reponse': "Réponse : neuf exposant neuf exposant neuf ! Attention, une tour d'exposants se lit de haut en bas. D'abord neuf exposant neuf, ça fait plus de trois cent quatre-vingt-sept millions. Puis neuf exposant ce nombre : un résultat de plus de trois cent soixante-neuf millions de chiffres ! Même en écrivant un chiffre par seconde, il te faudrait plus de onze ans pour l'écrire. Enregistre cette énigme pour la refaire plus tard."}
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
