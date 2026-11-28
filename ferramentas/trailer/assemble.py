# monta o trailer: cartão de abertura, cenas (30 qps) com fade, cartão final, trilha + sons dos golpes
import json, os, subprocess, glob, random
D = os.path.dirname(os.path.abspath(__file__)); TR = D + '/tr/'; SONS = '/home/user/Arena-de-honra-/sons/'
ORDER = ['vila', 'brunilda', 'deserto', 'farao', 'castelo', 'demonio', 'valrei']
FPS = 30; FD = 6  # quadros de fade
def sh(c): subprocess.run(c, shell=True, check=True)
segs = []; t = 0.0; events = []
# abertura: quadro da vila desfocado e escuro + logo
def card(name, bgimg, dur, out, br=-0.28):
    sh(f"ffmpeg -v error -y -loop 1 -t {dur} -r {FPS} -i {bgimg} -loop 1 -t {dur} -r {FPS} -i {TR}card_{name}.png "
       f"-filter_complex \"[0]scale=1280:720,boxblur=14:2,eq=brightness={br}:saturation=0.8,zoompan=z='1+0.0006*on':d=1:s=1280x720:fps={FPS}[b];"
       f"[1]format=rgba,fade=in:st=0.25:d=0.6:alpha=1,scale=1280:720[l];[b][l]overlay=0:0,fade=in:d=0.4,fade=out:st={dur-0.45}:d=0.45,format=yuv420p\" "
       f"-c:v libx264 -crf 21 -preset slow -r {FPS} {out}")
card('title', TR + 'vila/0060.png', 3.2, TR + 's0.mp4'); segs.append(TR + 's0.mp4'); t += 3.2
for i, n in enumerate(ORDER):
    fr = sorted(glob.glob(TR + n + '/*.png')); dur = len(fr) / FPS; out = TR + f's{i+1}.mp4'
    sh(f"ffmpeg -v error -y -framerate {FPS} -i {TR}{n}/%04d.png -vf \"fade=in:d={FD/FPS},fade=out:st={dur-FD/FPS}:d={FD/FPS},format=yuv420p\" -c:v libx264 -crf 21 -preset slow {out}")
    segs.append(out)
    last = -99
    for f, k in json.load(open(TR + n + '/sfx.json')):
        if k in ('ach', 'pick', 'lvl', 'click', 'hurt', 'die', 'jump'): continue
        if k != 'boss' and f - last < 4: continue
        last = f; events.append((t + f / FPS, k))
    t += dur
card('end', TR + 'valrei/0125.png', 4.8, TR + 's9.mp4', -0.5); segs.append(TR + 's9.mp4'); t += 4.8
open(TR + 'list.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs))
sh(f"ffmpeg -v error -y -f concat -safe 0 -i {TR}list.txt -c copy {TR}video.mp4")
# áudio
FILES = {'hit': ['hit_1', 'hit_2', 'hit_3'], 'heavy': ['heavy_1', 'heavy_2'], 'crit': ['crit_1', 'crit_2'], 'parry': ['parry_1'], 'swing': ['swing_1', 'swing_2', 'swing_3'],
         'shot': ['shot_1', 'shot_2'], 'spell': ['spell_1', 'spell_2'], 'boom': ['boom_1', 'boom_2'], 'zap': ['zap_1', 'zap_2'], 'boss': ['boss_1'], 'dash': ['dash_1'], 'heal': ['heal_1']}
VOL = {'swing': .35, 'boss': 1.0, 'boom': .7}
ev = [(tt, k) for tt, k in events if k in FILES][:120]
random.seed(3)
ins = f"-i {SONS}mus_chefe.mp3 " + ''.join(f"-i {SONS}{random.choice(FILES[k])}.mp3 " for tt, k in ev) + f"-i {SONS}boss_2.mp3 "
fl = f"[0]atrim=0:{t},afade=in:d=0.6,afade=out:st={t-2.2}:d=2.2,volume=0.55[m];"
for i, (tt, k) in enumerate(ev):
    fl += f"[{i+1}]adelay={int(tt*1000)}|{int(tt*1000)},volume={VOL.get(k,.55)}[a{i}];"
nb = len(ev) + 1
fl += f"[{nb}]adelay={int((t-4.6)*1000)}|{int((t-4.6)*1000)},volume=0.8[z];"
fl += "[m]" + ''.join(f"[a{i}]" for i in range(len(ev))) + f"[z]amix=inputs={len(ev)+2}:normalize=0:duration=first,alimiter=limit=0.95[out]"
open(TR + 'af.txt', 'w').write(fl)
sh(f"ffmpeg -v error -y {ins} -filter_complex_script {TR}af.txt -map [out] -ac 2 -ar 44100 {TR}audio.m4a")
sh(f"ffmpeg -v error -y -i {TR}video.mp4 -i {TR}audio.m4a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart {TR}trailer.mp4")
print('ok', round(t, 2), 's', len(ev), 'sons')
