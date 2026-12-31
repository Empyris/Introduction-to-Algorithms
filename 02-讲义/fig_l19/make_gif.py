# -*- coding: utf-8 -*-
import os
import matplotlib
matplotlib.use('Agg')
from PIL import Image
import make_figs as mf

os.makedirs('frames', exist_ok=True)
frames = []
ns = list(range(5, 56, 2))
for n in ns:
    p = 'frames/f%02d.png' % n
    # dpi=125：figsize 12.8x5.6 -> 1600x700（铁律 43 要求成图宽 >=1600 px），布局等比放大 1.25x
    mf.render(n, p, figsize=(12.8, 5.6), dpi=125, footer=False)
    im = Image.open(p).convert('RGB')
    im = im.convert('P', palette=Image.ADAPTIVE, colors=160)
    frames.append(im)
frames[0].save('fig1_anim.gif', save_all=True, append_images=frames[1:],
               duration=260, loop=0, optimize=True)
print('frames', len(frames), 'size', os.path.getsize('fig1_anim.gif'))
