#!/usr/bin/env python3

from PIL import Image
import numpy as np, random, sys

img = Image.open(sys.argv[1]).convert("RGB")
arr = np.array(img, dtype=np.uint8)
h, w = arr.shape[:2]

# sort horizontal slices by luminance
for y in range(0, h, random.randint(1, 4)):
    row = arr[y]
    lum = 0.299*row[:,0] + 0.587*row[:,1] + 0.114*row[:,2]
    threshold = random.randint(60, 180)
    mask = lum > threshold
    indices = np.where(mask)[0]
    if len(indices) > 1:
        start, end = indices[0], indices[-1]
        arr[y, start:end] = arr[y, start:end][np.argsort(lum[start:end])]

# shift red channel horizontally
offset = random.randint(10, 40)
arr[:, offset:, 0] = arr[:, :-offset, 0]

for _ in range(random.randint(8, 20)):
    bx = random.randint(0, w-80)
    by = random.randint(0, h-40)
    bw = random.randint(20, 80)
    bh = random.randint(10, 40)
    block = arr[by:by+bh, bx:bx+bw].copy()
    np.random.shuffle(block)
    arr[by:by+bh, bx:bx+bw] = block

tiles = random.randint(10, 30)
for _ in range(tiles):
    cx = random.randint(0, w - 200)
    cy = random.randint(0, h - 200)
    cw = random.randint(60, 300)
    ch = random.randint(40, 300)
    
    dx = cx + random.randint(-120, 120)
    dy = cy + random.randint(-80, 80)
    
    # Clamp destination
    dx = max(0, min(dx, w - cw))
    dy = max(0, min(dy, h - ch))

    # Re-clamp tile size to fit both source and destination
    cw = min(cw, w - cx, w - dx)
    ch = min(ch, h - cy, h - dy)

    if cw <= 0 or ch <= 0:
        continue

    tile = arr[cy:cy+ch, cx:cx+cw].copy()
    
    alpha = random.uniform(0.4, 0.9)
    arr[dy:dy+ch, dx:dx+cw] = (
        alpha* tile + (1 - alpha) * arr[dy:dy+ch, dx:dx+cw]
    ).astype(np.uint8)

Image.fromarray(arr).save("glitch_out.jpg")
print("Saved glitch_out.jpg")
