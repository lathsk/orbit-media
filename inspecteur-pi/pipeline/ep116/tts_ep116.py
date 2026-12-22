import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep116/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Six invités. Un trio se forme forcément ? Chaque paire d'invités se connaît, ou ne se connaît pas. Peut-on être sûr de trouver trois invités qui se connaissent tous, ou trois qui sont tous inconnus les uns des autres ? A : pas forcément. B : à coup sûr. Laquelle ?", '03_reponse': "Réponse B : à coup sûr ! Prends Léa. Les cinq autres sont, soit ses amis, soit des inconnus pour elle. Donc au moins trois sont du même côté. Disons trois amis de Léa. Si deux d'entre eux se connaissent, ils forment un trio avec elle. Sinon, ces trois-là sont inconnus les uns des autres. Dans les deux cas, le trio existe ! Mais avec seulement cinq invités, ça peut échouer. Envoie cette énigme à quelqu'un qui va se tromper."}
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
