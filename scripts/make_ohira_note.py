"""Builds notes/ohira_vs_ours/index.html. Spectrum is SCHEMATIC: piecewise power laws from Ohira+2011 formulas
(Eq. 36 ordering p_br,1 < p_br,ext < p_br,2), W51C break momenta from their Table 1, s=2.2, beta/alpha=1.2/6.5, delta=0.5 illustrative."""
import math
s, ba, d = 2.2, 1.2/6.5, 0.5
p1, p2 = 13.1, 124.0
x0, x1 = math.log10(5), math.log10(2000)
a, b = math.log10(p1), math.log10(p2)
sl1 = 2 - s; sl2 = 2 - (s + ba); sl3 = 2 - (s + 1.5*d + ba); slJ = 2 - (s + 1.5*d)
W, H, L, R_, T, B = 760, 400, 70, 20, 30, 60
ymin, ymax = -2.2, 0.15
X = lambda x: L + (x - x0) / (x1 - x0) * (W - L - R_)
Y = lambda y: T + (ymax - y) / (ymax - ymin) * (H - T - B)
def seg(points): return "M" + " L".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in points)
ya = sl1 * (a - x0); yb = ya + sl2 * (b - a); ye = yb + sl3 * (x1 - b)
ours = seg([(x0, 0), (a, ya), (b, yb), (x1, ye)])
yJ = ya + slJ * (x1 - a); yJB = ya + slJ * (b - a)
jac = seg([(x0, 0), (a, ya), (x1, yJ)])
ticks = "".join(f'<line x1="{X(math.log10(v)):.1f}" x2="{X(math.log10(v)):.1f}" y1="{H-B}" y2="{H-B+5}" class="ax"/><text x="{X(math.log10(v)):.1f}" y="{H-B+20}" class="tk" text-anchor="middle">{v}</text>' for v in (10, 100, 1000))
html = open('/Users/vdk/science/snr_diffusion/scripts/ohira_template.html').read()
for k, v in dict(OURS=ours, JAC=jac, TICKS=ticks, XA=f"{X(a):.1f}", XB=f"{X(b):.1f}", XEND=f"{X(x1):.1f}", XSTART=f"{X(x0):.1f}",
                 YTOP=f"{T}", YBOT=f"{H-B}", YA=f"{Y(ya):.1f}", YB=f"{Y(yb):.1f}", YE=f"{Y(ye):.1f}", YJ=f"{Y(yJ):.1f}", YJB=f"{Y(yJB):.1f}",
                 S1=f"{s:.2f}", S2=f"{s+ba:.2f}", S3=f"{s+1.5*d+ba:.2f}", SJ=f"{s+1.5*d:.2f}", W=str(W), H=str(H), XMID=f"{(X(a)+X(b))/2:.1f}",
                 XL=f"{(X(x0)+X(a))/2:.1f}", XR=f"{(X(b)+X(x1))/2:.1f}").items():
    html = html.replace("{{" + k + "}}", v)
open('/Users/vdk/science/snr_diffusion/notes/ohira_vs_ours/index.html', 'w').write(html)
print("ok", len(html))
