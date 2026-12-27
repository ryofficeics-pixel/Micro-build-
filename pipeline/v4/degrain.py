"""degrain.py FN_DIR SHOT "[frames]" x0 x1 y0 y1 : takes out denoiser grain that shows for a few frames in thin fog.
Inside the box, wherever a frame has clearly more fine detail than the frames around it, that detail is smoothed; the rest is untouched.
Originals go to FN_DIR/../pre_grain/ and are always read from there, so it can be run again."""
import cv2, numpy as np, os, shutil, sys

def hf(g): d = g - cv2.GaussianBlur(g, (0, 0), 1.6); return np.sqrt(cv2.GaussianBlur((d * d), (0, 0), 7))

def clean(im, around, box):
    x0, x1, y0, y1 = box; g = lambda a: cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype('f4')
    ref = np.median([hf(g(a)) for a in around], 0); e = hf(g(im))
    k = np.clip((e / (ref + .6) - 1.15) / .35, 0, 1); m = np.zeros_like(k); m[y0:y1, x0:x1] = 1
    k = cv2.GaussianBlur(k * m, (0, 0), 4) * cv2.GaussianBlur(m, (0, 0), 5); f = im.astype('f4')
    return np.clip(f + (cv2.GaussianBlur(f, (0, 0), 2.4) - f) * k[..., None] + .5, 0, 255).astype('u1'), k

if __name__ == '__main__':
    d, s, F = sys.argv[1].rstrip('/'), sys.argv[2], eval(sys.argv[3]); box = list(map(int, sys.argv[4:8]))
    b = os.path.join(os.path.dirname(d), 'pre_grain'); os.makedirs(b, exist_ok=True)
    src = lambda n: next((p for p in (f'{b}/{s}_{n:04d}.png', f'{d}/{s}_{n:04d}.png') if os.path.exists(p)), None)
    for n in F:
        if not os.path.exists(f'{b}/{s}_{n:04d}.png'): shutil.copy(f'{d}/{s}_{n:04d}.png', b)
        A = [cv2.imread(p) for i in range(-5, 6) if i and n + i not in F and (p := src(n + i))]
        o, k = clean(cv2.imread(src(n)), A, box); cv2.imwrite(f'{d}/{s}_{n:04d}.png', o); print(s, n, 'around', len(A), 'touched', round(float((k > .1).mean()), 3))
