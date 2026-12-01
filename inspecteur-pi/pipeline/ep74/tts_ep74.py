import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Trois dés : neuf ou dix, lequel gagne ? Tu lances trois dés, et tu additionnes. Pour faire neuf, il existe six combinaisons. Pour faire dix, aussi six. Donc c'est pareil ? Attention au piège ! Quel total sort le plus souvent ?", '03_reponse': "La réponse : le dix, un peu plus souvent ! Les dés sont différents, il faut les distinguer. Trois, trois, trois : une seule façon de faire neuf. Mais trois, trois, quatre : trois façons de faire dix, selon le dé qui donne le quatre. Au total, vingt-cinq façons pour neuf, vingt-sept pour dix, sur deux cent seize. Douze virgule cinq pour cent, contre onze virgule six. C'est le célèbre problème de Galilée. Envoie-la à quelqu'un qui va se tromper."}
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
