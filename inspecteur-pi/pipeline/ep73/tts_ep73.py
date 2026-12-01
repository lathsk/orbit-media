import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': 'Cent pièces, les yeux bandés : impossible ? Dix pièces sont posées côté pile, les quatre-vingt-dix autres côté face. Tu ne vois rien, et tu ne sens aucune différence. Tu peux déplacer les pièces, et les retourner. Fais deux tas qui ont exactement le même nombre de piles. Comment faire ?', '03_reponse': 'La réponse : fais un tas de dix pièces, et retourne-les toutes ! Imagine que ton petit tas contienne trois piles. Alors il en reste sept dans le gros tas. Tu retournes le petit tas : les trois piles deviennent faces, et les sept faces deviennent piles. Sept piles de chaque côté ! Ça marche toujours, quel que soit le tas. Pas besoin de savoir où sont les piles. Enregistre cette énigme pour la refaire plus tard.'}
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
