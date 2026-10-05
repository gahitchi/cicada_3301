"""T180: extract the distinct LP2 drawings (non-text, non-red ink) as binary rasters. Output ../crops/*.png and ../results/drawings.json"""
import csv, json, hashlib, numpy as np
from PIL import Image
from scipy import ndimage as nd
D = '/mnt/project-files/external/primary/iddqd/liber-primus__images--full/'
OUT = '/mnt/project-files/image-key/'
lines = list(csv.DictReader(open('/mnt/project-files/atomic/lines.csv')))
comps = []; seen = {}
for img in range(17, 75):
    a = np.asarray(Image.open(D + '%02d.jpg' % img).convert('RGB')).astype(np.int16)
    ink = (a.max(axis=2) < 128)                         # black/grey ink only; red #C00000 has R=192
    for L in lines:
        if int(L['img']) != img or L['located'] != 'True': continue
        y = float(L['y']); x0 = float(L['x_start']); x1 = float(L['x_end_img'] or L['x_end_pred'])
        ink[max(0, int(y - 75)):int(y + 75), max(0, int(x0 - 40)):int(x1 + 60)] = False
    lab, n = nd.label(nd.binary_dilation(ink, iterations=6))
    for i, sl in enumerate(nd.find_objects(lab)):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        m = ink[sl] & (lab[sl] == i + 1)
        if max(h, w) < 140 or m.sum() < 400: continue
        # dedupe: same drawing on later pages (exact bitmap or within 1% pixel difference at 1/4 scale)
        small = np.asarray(Image.fromarray(m.astype(np.uint8) * 255).resize((max(1, w // 4), max(1, h // 4)))) > 127
        key = None
        for k, (sm, nm) in seen.items():
            if sm.shape == small.shape and (sm != small).mean() < 0.01: key = k; break
            if sm.shape == small.shape and (sm != small[:, ::-1]).mean() < 0.01: key = k; break
        if key: comps[[c['name'] for c in comps].index(key)]['also'].append(img); continue
        name = 'i%02d_y%04d_x%04d' % (img, sl[0].start, sl[1].start)
        seen[name] = (small, name)
        Image.fromarray((~m).astype(np.uint8) * 255).save(OUT + 'crops/%s.png' % name)
        comps.append(dict(name=name, img=img, y0=sl[0].start, x0=sl[1].start, h=h, w=w, ink=int(m.sum()), also=[]))
json.dump(comps, open(OUT + 'results/drawings.json', 'w'), indent=0)
for c in comps: print(c['name'], c['h'], c['w'], c['ink'], c['also'])
print(len(comps))
