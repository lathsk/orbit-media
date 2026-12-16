import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep103/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Ce train fonce. Qu'est-ce qui recule ? L'inspecteur est sur le quai. Le train file vers la droite, sans jamais freiner. Et pourtant, à chaque instant, un morceau du train recule, par rapport au sol. Pas un passager qui marche. Pas une porte qui bouge. Un morceau de métal, bien fixé. Alors, c'est quoi ? Le toit, un bout de la roue, ou rien du tout ?", '03_reponse': "Un bout de la roue ! Une roue de train a un rebord, qui descend plus bas que le rail. Il l'empêche de dérailler. La roue roule sans glisser : le point qui touche le rail ne bouge pas, pendant un instant. La roue pivote autour de lui. Tout ce qui est au-dessus avance. Mais le rebord est en dessous : il part en arrière ! Enregistre cette énigme pour la refaire plus tard."}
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
