import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': "Égalité assurée ? Tu vas perdre ton pari ! Léa et Marc courent un cent mètres. Léa gagne : quand elle franchit la ligne, Marc est encore dix mètres derrière. Revanche ! Pour être gentille, Léa recule son départ de dix mètres. Elle doit courir cent dix mètres, et Marc toujours cent. Chacun court exactement à la même vitesse qu'avant. Alors : égalité, victoire de Marc, ou victoire de Léa ?", '03_reponse': "La réponse : Léa gagne encore ! Regarde la première course. Pendant que Léa fait cent mètres, Marc en fait quatre-vingt-dix. Donc pendant la revanche, quand Léa a couru cent mètres, Marc en a couru quatre-vingt-dix. Ils sont alors tous les deux à dix mètres de l'arrivée, côte à côte ! Il reste un petit sprint. Et qui est la plus rapide ? Léa ! Quand elle arrive, Marc est encore à un mètre de la ligne. Envoie cette énigme à quelqu'un qui va se tromper."}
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
