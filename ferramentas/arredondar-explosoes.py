# Arredonda os quadros das explosões em pixel art (efeitos/pixel/explosion-*.png) que encostam na borda do quadro:
# sem isto a fumaça aparece no jogo como um bloco cortado reto. Só mexe nos quadros que tocam a borda. Pode rodar de novo (não muda mais nada).
import glob, math, os
import numpy as np
from PIL import Image
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'efeitos', 'pixel')
for f in sorted(glob.glob(P + '/explosion-*.png')):
    im = Image.open(f).convert('RGBA'); a = np.array(im); h = a.shape[0]; muda = 0
    for i in range(a.shape[1] // h):
        c = a[:, i * h:(i + 1) * h]
        if max((c[0, :, 3] > 0).mean(), (c[-1, :, 3] > 0).mean(), (c[:, 0, 3] > 0).mean(), (c[:, -1, 3] > 0).mean()) < .04: continue
        for y in range(h):
            for x in range(h):
                dx, dy = (x + .5) / h * 2 - 1, (y + .5) / h * 2 - 1; t = math.atan2(dy, dx)
                # contorno em gomos, como fumaça: ondas que mudam de lugar a cada quadro
                r = .9 + .055 * abs(math.sin(2.5 * t + i * .7)) + .03 * math.sin(7 * t - i * 1.1)
                if math.hypot(dx, dy) > r: c[y, x] = 0; muda += 1
    if muda: Image.fromarray(a).save(f, optimize=True); print(os.path.basename(f), muda)
