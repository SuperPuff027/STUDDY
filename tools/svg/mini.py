"""Kleine SVG-Bausteine für Lösungs-PDFs: gerichtete Graphen und einfache Ersatzschaltbilder."""
import math

HEAD = '<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="DejaVu Sans" font-size="12"><defs><marker id="ar" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M0,1 L9,5 L0,9 z" fill="#1d2433"/></marker></defs>'

def graph(nodes, edges, w=320, h=170):
    """nodes: {name: (x, y, label)}; edges: [(von, nach, label, bend)] – bend > 0 biegt nach links."""
    s = [HEAD.format(w=w, h=h)]
    for a, b, lab, bend in edges:
        x1, y1, _ = nodes[a]; x2, y2, _ = nodes[b]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        cx, cy = mx + nx * bend, my + ny * bend
        s.append(f'<path d="M{x1},{y1} Q{cx},{cy} {x2},{y2}" fill="none" stroke="#1d2433" stroke-width="1.4"/>')
        # Pfeil in der Mitte der Kurve
        px, py = 0.25 * x1 + 0.5 * cx + 0.25 * x2, 0.25 * y1 + 0.5 * cy + 0.25 * y2
        tx, ty = (x2 - x1) * 0.5 + (cx - x1) * 0 , 0
        tx, ty = (x2 - x1), (y2 - y1)
        tl = math.hypot(tx, ty) or 1
        s.append(f'<path d="M{px - tx / tl * 4},{py - ty / tl * 4} L{px + tx / tl * 4},{py + ty / tl * 4}" stroke="#1d2433" marker-end="url(#ar)"/>')
        k = -1 if bend < 0 else 1
        s.append(f'<text x="{px + k * nx * 11}" y="{py + k * ny * 11 + 4}" text-anchor="middle" fill="#3b5bdb">{lab}</text>')
    for n, (x, y, lab) in nodes.items():
        if lab == 'GND':
            s.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#1d2433"/><path d="M{x-9},{y+9} H{x+9}" stroke="#1d2433" stroke-width="2.4"/><path d="M{x},{y} V{y+9}" stroke="#1d2433"/>')
        else:
            s.append(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff" stroke="#1d2433"/><text x="{x}" y="{y + 4}" text-anchor="middle">{lab}</text>')
    s.append('</svg>')
    return ''.join(s)


def _res(x, y, lab, vertical=False):
    if vertical:
        return f'<rect x="{x-7}" y="{y-16}" width="14" height="32" fill="#fff" stroke="#1d2433" stroke-width="1.4"/><text x="{x+12}" y="{y+4}">{lab}</text>'
    return f'<rect x="{x-16}" y="{y-7}" width="32" height="14" fill="#fff" stroke="#1d2433" stroke-width="1.4"/><text x="{x}" y="{y-11}" text-anchor="middle">{lab}</text>'


def _src(x, y, lab, art='u', gesteuert=False, lab_links=False):
    """Quelle zwischen (x, y-16) und (x, y+16); art 'u' Spannung (Pfeil neben), 'i' Strom."""
    if gesteuert:
        k = f'<path d="M{x},{y-15} L{x+15},{y} L{x},{y+15} L{x-15},{y} Z" fill="#fff" stroke="#1d2433" stroke-width="1.4"/>'
    else:
        k = f'<circle cx="{x}" cy="{y}" r="14" fill="#fff" stroke="#1d2433" stroke-width="1.4"/>'
    if art == 'u':
        k += f'<path d="M{x},{y-15} V{y+15}" stroke="#1d2433"/>'
        ax = x - 24 if lab_links else x + 24
        k += f'<path d="M{ax},{y-14} V{y+12}" stroke="#1d2433" marker-end="url(#ar)"/>'
        k += f'<text x="{ax - 4 if lab_links else ax + 4}" y="{y+4}" text-anchor="{"end" if lab_links else "start"}">{lab}</text>'
    else:
        k += f'<path d="M{x},{y+9} V{y-7}" stroke="#1d2433" marker-end="url(#ar)"/>' if not gesteuert else f'<path d="M{x-15},{y} H{x+15}" stroke="#1d2433"/><path d="M{x},{y+9} V{y-7}" stroke="#1d2433" marker-end="url(#ar)"/>'
        k += f'<text x="{x+20}" y="{y+4}">{lab}</text>'
    return k


def zweitor_serien_esb(r1, q1, r2, q2, gesteuert=(True, True), w=420, h=130):
    """Je Tor: Längswiderstand + Spannungsquelle nach unten (z. B. ESB der R-Matrix: r11 + CCVS r12 i2)."""
    s = [HEAD.format(w=w, h=h)]
    top, bot = 30, 110
    # Tor 1
    s.append(f'<circle cx="20" cy="{top}" r="3" fill="#fff" stroke="#1d2433"/><circle cx="20" cy="{bot}" r="3" fill="#fff" stroke="#1d2433"/>')
    s.append(f'<path d="M23,{top} H130 V{top+24} M130,{top+56} V{bot} H23" fill="none" stroke="#1d2433" stroke-width="1.4"/>')
    if r1: s.append(_res(75, top, r1))
    s.append(_src(130, top + 40, q1, 'u', gesteuert[0]))
    s.append(f'<path d="M20,{top+12} V{bot-12}" stroke="#1d2433" marker-end="url(#ar)"/><text x="6" y="{(top+bot)/2+4}">u₁</text><text x="28" y="{top+16}">i₁ →</text>')
    # Tor 2
    x0 = w - 20
    s.append(f'<circle cx="{x0}" cy="{top}" r="3" fill="#fff" stroke="#1d2433"/><circle cx="{x0}" cy="{bot}" r="3" fill="#fff" stroke="#1d2433"/>')
    s.append(f'<path d="M{x0-3},{top} H{w-130} V{top+24} M{w-130},{top+56} V{bot} H{x0-3}" fill="none" stroke="#1d2433" stroke-width="1.4"/>')
    if r2: s.append(_res(w - 75, top, r2))
    s.append(_src(w - 130, top + 40, q2, 'u', gesteuert[1], lab_links=True))
    s.append(f'<path d="M{x0},{top+12} V{bot-12}" stroke="#1d2433" marker-end="url(#ar)"/><text x="{x0+6}" y="{(top+bot)/2+4}">u₂</text><text x="{x0-8}" y="{top+16}" text-anchor="end">← i₂</text>')
    s.append('</svg>')
    return ''.join(s)


def eintor_serie(r, q, w=300, h=130, gesteuert=False):
    """Eintor: Klemme oben, R längs, Spannungsquelle nach unten (Zweipolersatzschaltung nach Thévenin)."""
    s = [HEAD.format(w=w, h=h)]
    top, bot = 30, 110
    s.append(f'<circle cx="20" cy="{top}" r="3" fill="#fff" stroke="#1d2433"/><circle cx="20" cy="{bot}" r="3" fill="#fff" stroke="#1d2433"/>')
    s.append(f'<path d="M23,{top} H130 V{top+24} M130,{top+56} V{bot} H23" fill="none" stroke="#1d2433" stroke-width="1.4"/>')
    s.append(_res(75, top, r))
    s.append(_src(130, top + 40, q, 'u', gesteuert))
    s.append(f'<path d="M20,{top+12} V{bot-12}" stroke="#1d2433" marker-end="url(#ar)"/><text x="6" y="{(top+bot)/2+4}">u₁</text><text x="28" y="{top+16}">i₁ →</text>')
    s.append('</svg>')
    return ''.join(s)


def kennlinie(kurven, xr, yr, xlab='u', ylab='i', punkte=(), w=340, h=240, xstep=1, ystep=1, xticklab=None, yticklab=None):
    """kurven: [(punktliste [(x,y),…], farbe, beschriftung)]; punkte: [(x, y, text)]. Achsen in Dateneinheiten."""
    (x0, x1), (y0, y1) = xr, yr
    m = 28
    X = lambda x: m + (x - x0) / (x1 - x0) * (w - 2 * m)
    Y = lambda y: h - m - (y - y0) / (y1 - y0) * (h - 2 * m)
    s = [HEAD.format(w=w, h=h)]
    k = x0
    while k <= x1 + 1e-9:
        s.append(f'<path d="M{X(k)},{Y(y0)} V{Y(y1)}" stroke="#dde2ee"/>'); k += xstep
    k = y0
    while k <= y1 + 1e-9:
        s.append(f'<path d="M{X(x0)},{Y(k)} H{X(x1)}" stroke="#dde2ee"/>'); k += ystep
    s.append(f'<path d="M{X(x0)},{Y(0)} H{X(x1)+8}" stroke="#1d2433" marker-end="url(#ar)"/><path d="M{X(0)},{Y(y0)} V{Y(y1)-8}" stroke="#1d2433" marker-end="url(#ar)"/>')
    s.append(f'<text x="{X(x1)+4}" y="{Y(0)+16}" text-anchor="end">{xlab}</text><text x="{X(0)+6}" y="{Y(y1)-4}">{ylab}</text>')
    if xticklab: s.append(f'<path d="M{X(xticklab[0])},{Y(0)-3} V{Y(0)+3}" stroke="#1d2433"/><text x="{X(xticklab[0])}" y="{Y(0)+15}" text-anchor="middle" font-size="11">{xticklab[1]}</text>')
    if yticklab: s.append(f'<path d="M{X(0)-3},{Y(yticklab[0])} H{X(0)+3}" stroke="#1d2433"/><text x="{X(0)-5}" y="{Y(yticklab[0])+4}" text-anchor="end" font-size="11">{yticklab[1]}</text>')
    for pts, farbe, lab in kurven:
        d = ' '.join(('M' if i == 0 else 'L') + f'{X(x):.1f},{Y(y):.1f}' for i, (x, y) in enumerate(pts))
        s.append(f'<path d="{d}" fill="none" stroke="{farbe}" stroke-width="2.2"/>')
        if lab:
            xe, ye = pts[-1]; s.append(f'<text x="{X(xe)-4}" y="{Y(ye)-6}" text-anchor="end" fill="{farbe}">{lab}</text>')
    for x, y, t in punkte:
        s.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="4" fill="#d6336c"/><text x="{X(x)+6}" y="{Y(y)+16}" fill="#d6336c">{t}</text>')
    s.append('</svg>')
    return ''.join(s)
