import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='ep133/voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Cinq engrenages en cercle : ça tourne ? L'inspecteur relie cinq engrenages en anneau fermé. Chaque engrenage touche ses deux voisins. Il fait tourner le premier dans le sens des aiguilles d'une montre. Que se passe-t-il ? A : ils tournent tous. B : tout se bloque. C : un seul reste immobile.", '03_reponse': "Réponse : B, tout se bloque ! L'astuce : deux engrenages qui se touchent tournent toujours en sens inverse. Le premier tourne dans un sens, le deuxième dans l'autre, le troisième comme le premier, le quatrième comme le deuxième, et le cinquième comme le premier. Mais il touche le premier, qui tourne déjà dans ce sens : impossible ! Avec un nombre impair d'engrenages, l'anneau se bloque. Avec quatre ou six, ça tournerait. Enregistre cette énigme pour la refaire plus tard."}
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
