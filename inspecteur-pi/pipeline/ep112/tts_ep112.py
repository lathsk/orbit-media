import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep112/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Droite ou courbe : laquelle gagne la course ? L'inspecteur lâche deux billes en même temps, du même point de départ vers le même point d'arrivée, plus bas. L'une suit une piste toute droite. L'autre, une piste courbée, qui plonge d'abord. A : la droite gagne. B : la courbe gagne. C : égalité. Laquelle ?", '03_reponse': "Réponse B, la courbe gagne ! Pourtant, la ligne droite est le chemin le plus court. Mais la courbe plonge d'abord : la bille prend vite de la vitesse, et garde cet élan jusqu'à l'arrivée. Ici, elle met environ seize pour cent de temps en moins. Cette courbe s'appelle une cycloïde : c'est la trajectoire d'un point sur une roue qui roule. Le chemin le plus court n'est pas le plus rapide ! Envoie cette énigme à quelqu'un qui va se tromper."}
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
