import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep119/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Cette réponse va te surprendre. Je lance un dé, jusqu'au premier six. En moyenne, il faut six lancers. Maintenant, je ne garde que les parties où tous les lancers sont pairs : deux, quatre ou six. Dans ces parties-là, il faut combien de lancers en moyenne ?", '03_reponse': "Réponse : un lancer et demi ! Une partie d'un seul lancer : le six tout seul, une chance sur six. De deux lancers : deux puis six, ou quatre puis six, une chance sur dix-huit. De trois lancers : quatre façons, une chance sur cinquante-quatre. À chaque lancer de plus, trois fois moins probable ! Les parties courtes dominent : deux sur trois durent un seul lancer. Au total, un lancer et demi en moyenne. Enregistre cette énigme pour la refaire plus tard."}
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
