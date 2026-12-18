import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep107/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Tu chauffes cet anneau : le trou rétrécit ? L'inspecteur tient un anneau de métal, avec un trou au milieu. Il le pose sur une flamme, et le métal chauffe. Un métal qui chauffe se dilate. Alors, que devient le trou ? A : il rétrécit. B : il reste pareil. C : il grandit. Lequel ?", '03_reponse': "Le trou grandit ! Réponse C. Tout l'anneau se dilate, trou compris. Imagine une photo de l'anneau, agrandie : le trou grandit avec elle. Chaque morceau de métal s'écarte de ses voisins, alors le cercle entier s'élargit. C'est pour ça qu'on passe un couvercle métallique de bocal sous l'eau chaude : il s'élargit, et il se dévisse. Enregistre cette énigme pour la refaire plus tard."}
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
