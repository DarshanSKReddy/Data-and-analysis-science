from PIL import Image
import numpy as np, os

path = "/mnt/data/Darshan_SK_Git_Cheat_Sheet_Word_for_Word.png"
im = Image.open(path).convert("RGB")
arr = np.array(im).astype(np.int16)

# Recolor the two exact body-text inks used in the existing poster.
# Heading/title blue (#142B63) and all panel borders/backgrounds remain unchanged.
body_ink = np.array([23, 36, 58])       # #17243A
code_ink = np.array([24, 60, 112])      # #183C70

dist_body = np.max(np.abs(arr - body_ink), axis=2)
dist_code = np.max(np.abs(arr - code_ink), axis=2)

# Include anti-aliased edge pixels close to the body/code inks while excluding
# the distinct blue heading color.
mask = (dist_body <= 5) | (dist_code <= 5)
arr[mask] = np.array([0, 0, 0], dtype=np.int16)

out = "/mnt/data/Darshan_SK_Git_Cheat_Sheet_Black_Text_Blue_Headings.png"
Image.fromarray(arr.astype(np.uint8), "RGB").save(out, "PNG", optimize=True)

print(f"Updated image saved: {out}")
print(f"Dimensions: {im.width} × {im.height}")
print("Body and code text changed to black; blue headings, borders, and backgrounds preserved.")
