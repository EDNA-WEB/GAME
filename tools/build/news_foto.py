"""Obrázky pre televízne správy v kapitole 5: moderátor (c6n.jpg, 4x2), rodičia (c6r.jpg, 4x2) a Mickyho fotka (c6m.jpg).
Vstup: snímky postáv na zelenom pozadí n_a0..7.png, n_p0..7.png, n_m.png (1280x720). python3 tools/build/news_foto.py /cesta"""
import sys, random
import numpy as np, cv2
D = sys.argv[1] + '/'; W, H = 1280, 720
def key(n):
    a = cv2.imread(D + n).astype(np.float32); b, g, r = a[..., 0], a[..., 1], a[..., 2]
    k = np.clip((g - np.maximum(r, b) - 14) / 90, 0, 1); al = cv2.GaussianBlur(1 - k, (3, 3), 0)
    a[..., 1] = np.minimum(g, np.maximum(r, b) + 6); return a, al[..., None]
def studio():
    y = np.linspace(0, 1, H)[:, None, None]; bg = np.array([92, 50, 18]) * (1.25 - y) + np.array([40, 22, 10]) * y
    bg = np.repeat(bg, W, 1).astype(np.uint8); random.seed(4)
    for i in range(9): cv2.rectangle(bg, (i * 150 - 20, 90), (i * 150 + 108, 470), (150 - i * 6, 96, 38), -1); cv2.rectangle(bg, (i * 150 - 20, 90), (i * 150 + 108, 470), (190, 130, 60), 2)
    for i in range(60): x, w = random.randint(0, W), random.randint(8, 30); cv2.rectangle(bg, (x, 470 - random.randint(20, 260)), (x + w, 470), (120, 74, 28), -1)
    return cv2.GaussianBlur(bg, (0, 0), 7).astype(np.float32)
def house():
    bg = np.zeros((H, W, 3), np.uint8); bg[:] = (196, 190, 182)
    for y in range(0, H, 34): cv2.line(bg, (0, y), (W, y), (160, 156, 150), 3)
    cv2.rectangle(bg, (90, 60), (430, 470), (120, 108, 92), -1); cv2.rectangle(bg, (112, 82), (408, 448), (60, 50, 44), -1); cv2.line(bg, (260, 82), (260, 448), (120, 108, 92), 14)
    cv2.rectangle(bg, (900, 40), (1190, 720), (92, 84, 78), -1); cv2.rectangle(bg, (925, 66), (1165, 720), (40, 52, 108), -1)
    return cv2.GaussianBlur(bg, (0, 0), 9).astype(np.float32) * .8
def poly(im, P, c): cv2.fillPoly(im, [np.int32(np.array(P) * 16)], c, cv2.LINE_AA, 4)
def suit(im, dx):
    P = lambda L: [(x + dx, y + 38) for x, y in L]
    poly(im, P([(596, 455), (740, 455), (700, 720), (640, 720)]), (236, 234, 230))
    poly(im, P([(592, 452), (668, 505), (618, 540)]), (248, 246, 243)); poly(im, P([(746, 452), (668, 505), (718, 540)]), (248, 246, 243))
    poly(im, P([(652, 500), (684, 500), (692, 528), (668, 540), (644, 528)]), (36, 30, 150)); poly(im, P([(650, 536), (686, 536), (704, 720), (632, 720)]), (40, 34, 168))
    for y in range(556, 720, 34): cv2.line(im, (int(638 + dx), y + 54), (int(698 + dx), y + 30), (70, 62, 210), 5, cv2.LINE_AA)
    poly(im, P([(584, 446), (560, 560), (602, 566), (586, 594), (650, 720), (560, 720), (520, 470)]), (74, 50, 36)); poly(im, P([(754, 446), (778, 560), (736, 566), (752, 594), (688, 720), (778, 720), (818, 470)]), (74, 50, 36))
    for a in ([(584, 446), (560, 560), (602, 566), (586, 594), (650, 720)], [(754, 446), (778, 560), (736, 566), (752, 594), (688, 720)]): cv2.polylines(im, [np.int32(P(a))], False, (44, 28, 20), 2, cv2.LINE_AA)
def desk(im):
    poly(im, [(0, 640), (W, 640), (W, H), (0, H)], (70, 44, 24)); cv2.line(im, (0, 640), (W, 640), (220, 170, 90), 5)
def comp(n, bg, f=None):
    a, al = key(n)
    if f: a = a.astype(np.uint8).copy(); f(a); a = a.astype(np.float32)
    return np.clip(bg * (1 - al) + a * al, 0, 255).astype(np.uint8)
def sheet(L, o):
    L = [cv2.resize(q, (640, 360), interpolation=cv2.INTER_AREA) for q in L]; s = np.vstack([np.hstack(L[:4]), np.hstack(L[4:])]); cv2.imwrite('game/a/' + o, s, [cv2.IMWRITE_JPEG_QUALITY, 84])
if __name__ == '__main__':
    st, ho = studio(), house(); A = []
    for i in range(8):
        im = comp(f'n_a{i}.png', st, lambda a: suit(a, 0)); im = cv2.warpAffine(im, np.float32([[1.12, 0, -330], [0, 1.12, -110]]), (W, H), borderMode=cv2.BORDER_REPLICATE); desk(im); A.append(im)
    sheet(A, 'c6n.jpg')
    sheet([cv2.warpAffine(comp(f'n_p{i}.png', ho), np.float32([[1.35, 0, -230], [0, 1.35, -180]]), (W, H)) for i in range(8)], 'c6r.jpg')
    bg = np.zeros((H, W, 3), np.float32); bg[:] = (206, 178, 140); m = comp('n_m.png', bg); cv2.imwrite('game/a/c6m.jpg', cv2.resize(m[270:270 + 380, 520:520 + 360], (504, 532), interpolation=cv2.INTER_CUBIC), [cv2.IMWRITE_JPEG_QUALITY, 86])
