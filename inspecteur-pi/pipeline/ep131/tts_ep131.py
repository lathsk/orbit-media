import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep131/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Aucun rayon n'est donné : trouve l'aire ! L'inspecteur trace deux cercles avec le même centre. Dans le grand cercle, il dessine une corde de dix centimètres. Cette corde touche juste le petit cercle, sans le traverser. Quelle est l'aire de la couronne entre les deux cercles ? A : vingt-cinq pi centimètres carrés. B : impossible, il manque des données. C : cent pi centimètres carrés.", '03_reponse': "Réponse : A, vingt-cinq pi ! L'astuce : relie le centre au milieu de la corde, puis à son bout. Tu obtiens un triangle rectangle : le petit rayon, la moitié de la corde, c'est-à-dire cinq, et le grand rayon. Donc grand rayon au carré, moins petit rayon au carré, égale vingt-cinq. Et l'aire de la couronne, c'est pi fois cette différence : environ soixante-dix-huit virgule cinq centimètres carrés ! Enregistre cette énigme pour la refaire plus tard."}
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
