Datamosher
---
A glitch art tool that applies pixel sorting, chromatic aberration, block corruption, and overlapping tile effects to images. Built from scratch using Pillow and NumPy.

![demo](assets/demo.jpg) 

### Effects:
- Luminance-threshold pixel sorting on horizontal slices
- Red channel horizontal offset (chromatic aberration)
- Random block shuffling
- Semi-transparent overlapping tile displacement

### Usage:
```bash
python datamosh.py input.jpg
```

Output saved as glitch_out.jpg.


