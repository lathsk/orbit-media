import os, sys, json, base64, wave, urllib.request, time
KEY=os.environ['GKEY']
MODEL='gemini-2.5-flash-preview-tts'; VOICE='Puck'; OUT='voix'
os.makedirs(OUT,exist_ok=True)
STYLE="Say in an energetic, friendly, playful way: "
SEG={'01_histoire': 'Elle gagne deux fois. Gagne-t-elle vraiment ? Léa et Marc lancent chacun cent ballons. Lundi, Léa marque huit paniers sur dix. Marc en marque soixante-trois sur quatre-vingt-dix. Mardi, Léa marque trente-six sur quatre-vingt-dix. Marc, trois sur dix. Chaque jour, Léa réussit mieux. Alors sur les deux jours, qui a le meilleur score ?', '03_reponse': "La réponse : Marc ! Et largement. Compte tous les paniers. Léa : huit plus trente-six, soit quarante-quatre sur cent. Marc : soixante-trois plus trois, soit soixante-six sur cent. Le secret ? Marc a fait presque tous ses tirs le bon jour. Léa, presque tous le mauvais jour. Les statisticiens appellent ça le paradoxe de Simpson. Maintenant, envoie cette énigme à quelqu'un qui va se tromper."}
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
