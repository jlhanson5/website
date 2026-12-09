"""SVG artwork for the site: hero network banner, theme illustrations, pubs-per-year chart."""
import math, random


def hero_network(w=1200, h=420, n=70, seed=7):
    rnd = random.Random(seed)
    pts = []
    while len(pts) < n:
        x, y = rnd.uniform(0, w), rnd.uniform(10, h - 10)
        # denser toward the right side
        if rnd.random() < (x / w) ** 0.6 and all(math.dist((x, y), p) > 38 for p in pts):
            pts.append((x, y))
    edges = set()
    for i, p in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: math.dist(p, pts[j]))[1:4]
        for j in near:
            if math.dist(p, pts[j]) < 170:
                edges.add(tuple(sorted((i, j))))
    hubs = set(rnd.sample(range(n), 9))
    out = [f'<svg class="hero-art" viewBox="0 0 {w} {h}" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">',
           '<defs><linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
           '<stop offset=".5" stop-color="#fff" stop-opacity=".3"/><stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>'
           f'<mask id="m"><rect width="{w}" height="{h}" fill="url(#fade)"/></mask></defs><g mask="url(#m)">']
    for i, j in sorted(edges):
        (x1, y1), (x2, y2) = pts[i], pts[j]
        mx, my = (x1 + x2) / 2 + (y2 - y1) * 0.12, (y1 + y2) / 2 - (x2 - x1) * 0.12
        cls = "e hot" if (i in hubs and j in hubs) or (i in hubs and rnd.random() < .5) else "e"
        out.append(f'<path class="{cls}" d="M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}"/>')
    for i, (x, y) in enumerate(pts):
        if i in hubs:
            out.append(f'<circle class="halo" cx="{x:.0f}" cy="{y:.0f}" r="11"/><circle class="hub" cx="{x:.0f}" cy="{y:.0f}" r="4.5"/>')
        else:
            out.append(f'<circle class="n" cx="{x:.0f}" cy="{y:.0f}" r="{rnd.choice([2.2, 2.8, 3.4])}"/>')
    out.append("</g></svg>")
    return "".join(out)


# ---- theme illustrations: 120x90 line art; .ln = line, .fl = soft fill, .ac = accent ----
ICONS = {
"brain": '''
<path class="fl" d="M30,60 C18,58 14,44 22,36 C20,24 34,16 44,20 C50,10 68,10 74,18 C86,14 100,24 98,36 C108,42 104,58 92,60 C88,68 74,70 68,64 C60,70 46,70 42,62 C36,66 30,64 30,60 Z"/>
<path class="ln" d="M30,60 C18,58 14,44 22,36 C20,24 34,16 44,20 C50,10 68,10 74,18 C86,14 100,24 98,36 C108,42 104,58 92,60 C88,68 74,70 68,64 C60,70 46,70 42,62 C36,66 30,64 30,60 Z"/>
<path class="ln" d="M70,65 C71,72 73,78 77,83 M86,61 C92,64 93,70 87,73"/>
<path class="ln thin" d="M38,29 C45,33 42,41 51,44 M60,21 C57,31 66,35 63,45 M81,27 C76,35 85,40 82,49 M33,48 C41,49 45,56 54,54"/>
<circle class="ac" cx="63" cy="45" r="4"/><circle class="ac2" cx="63" cy="45" r="9"/>
''',
"reward": '''
<path class="ln thin" d="M18,62 L40,40 L62,52 L84,26 L104,38 M40,40 L44,72 L62,52 M84,26 L80,62 L104,38 M62,52 L80,62"/>
<path class="ln acl" d="M18,62 L40,40 L62,52 L84,26"/>
<circle class="nd" cx="18" cy="62" r="5"/><circle class="nd" cx="40" cy="40" r="5"/><circle class="nd" cx="62" cy="52" r="5"/>
<circle class="nd" cx="44" cy="72" r="4"/><circle class="nd" cx="80" cy="62" r="4"/><circle class="nd" cx="104" cy="38" r="4"/>
<circle class="ac2" cx="84" cy="26" r="12"/>
<path class="ac" d="M84,17 L86.6,23.4 L93.5,23.9 L88.2,28.3 L89.9,35 L84,31.3 L78.1,35 L79.8,28.3 L74.5,23.9 L81.4,23.4 Z"/>
''',
"family": '''
<path class="fl" d="M14,46 L42,22 L70,46 V78 H14 Z"/>
<path class="ln" d="M8,50 L42,20 L76,50 M14,45 V78 H70 V45"/>
<circle class="ln" cx="35" cy="50" r="5"/><path class="ln" d="M27,72 C27,62 43,62 43,72"/>
<circle class="ln" cx="52" cy="58" r="3.5"/><path class="ln" d="M46,72 C46,65 58,65 58,72"/>
<rect class="bar" x="84" y="60" width="7" height="18" rx="1.5"/>
<rect class="bar" x="94" y="48" width="7" height="30" rx="1.5"/>
<rect class="ac" x="104" y="34" width="7" height="44" rx="1.5"/>
<path class="ln thin" d="M80,78 H114"/>
''',
"methods": '''
<ellipse class="fl" cx="34" cy="38" rx="20" ry="25"/><ellipse class="ln" cx="34" cy="38" rx="20" ry="25"/>
<ellipse class="fl" cx="44" cy="46" rx="20" ry="25"/><ellipse class="ln" cx="44" cy="46" rx="20" ry="25"/>
<ellipse class="card" cx="54" cy="54" rx="20" ry="25"/><ellipse class="ln" cx="54" cy="54" rx="20" ry="25"/>
<path class="ln thin" d="M54,31 V77 M42,46 C48,50 48,58 42,62 M66,46 C60,50 60,58 66,62"/>
<path class="ln thin" d="M80,80 V22 M80,80 H114"/>
<path class="ln acl" d="M83,74 L112,30"/>
<circle class="nd" cx="87" cy="70" r="2.6"/><circle class="nd" cx="92" cy="58" r="2.6"/><circle class="nd" cx="96" cy="61" r="2.6"/>
<circle class="nd" cx="101" cy="47" r="2.6"/><circle class="nd" cx="106" cy="42" r="2.6"/><circle class="nd" cx="109" cy="31" r="2.6"/>
''',
}

THEMES = [
    ("brain", "Early adversity &amp; the developing brain",
     "How poverty, maltreatment, and neglect shape the hippocampus, amygdala, prefrontal cortex, and white matter from infancy through adolescence.",
     "adversity"),
    ("reward", "Reward &amp; socio-emotional circuits",
     "How stress alters the ventral striatum and related circuits for reward and social learning, and how those changes relate to depression, anxiety, and behavior problems.",
     "reward"),
    ("family", "Family economics &amp; child mental health",
     "How family income, wealth, debt, and housing instability relate to children&rsquo;s development and mental health, with an eye toward policy.",
     "wealth|income|economic|poverty|housing"),
    ("methods", "Brain age &amp; reproducible neuroimaging",
     "Testing the reliability of brain age algorithms, MRI quality, and segmentation tools, and using preregistered and multiverse designs.",
     "brain age|reliability|quality"),
]


def themes_html():
    cards = []
    for key, title, body, query in THEMES:
        cards.append(
            f'<article class="theme"><svg class="theme-art" viewBox="0 0 120 90" aria-hidden="true">{ICONS[key]}</svg>'
            f'<h3>{title}</h3><p>{body}</p>'
            f'<a class="theme-link" href="#publications" data-q="{query}">Show these papers</a></article>')
    return '<div class="themes">' + "".join(cards) + "</div>"


def pubs_chart(counts):
    """counts: dict year->n. Single-series bar chart, inline SVG, hover tooltips, table fallback."""
    years = list(range(min(counts), max(counts) + 1))
    vals = [counts.get(y, 0) for y in years]
    W, H, L, R, T, B = 760, 230, 34, 8, 18, 28
    pw, ph = W - L - R, H - T - B
    top = max(4, math.ceil(max(vals) / 4) * 4)
    step = pw / len(years)
    bw = step - 2  # 2px surface gap between adjacent bars
    out = [f'<svg class="chart" viewBox="0 0 {W} {H}" role="img" aria-label="Bar chart of publications per year, {years[0]} to {years[-1]}">']
    for k in range(0, top + 1, top // 4):
        y = T + ph - ph * k / top
        out.append(f'<line class="grid" x1="{L}" x2="{W - R}" y1="{y:.1f}" y2="{y:.1f}"/>'
                   f'<text class="tick" x="{L - 6}" y="{y + 4:.1f}" text-anchor="end">{k}</text>')
    peak = max(vals)
    for i, (yr, v) in enumerate(zip(years, vals)):
        x = L + i * step + 1
        hgt = ph * v / top
        y0 = T + ph
        r = min(4, bw / 2, hgt)
        if v:
            # rounded data-end on top, square on baseline
            d = (f"M{x:.1f},{y0} V{y0 - hgt + r:.1f} Q{x:.1f},{y0 - hgt:.1f} {x + r:.1f},{y0 - hgt:.1f} "
                 f"H{x + bw - r:.1f} Q{x + bw:.1f},{y0 - hgt:.1f} {x + bw:.1f},{y0 - hgt + r:.1f} V{y0} Z")
            out.append(f'<path class="bar" d="{d}"/>')
        label = f"{yr}: {v} paper{'s' if v != 1 else ''}"
        out.append(f'<rect class="hit" x="{x - 1:.1f}" y="{T}" width="{step:.1f}" height="{ph + B}" data-tip="{label}" data-year="{yr}"><title>{label}</title></rect>')
        if v == peak or yr == years[-1]:
            out.append(f'<text class="val" x="{x + bw / 2:.1f}" y="{y0 - hgt - 6:.1f}" text-anchor="middle">{v}</text>')
        if yr % 2 == 0 or yr == years[-1]:
            out.append(f'<text class="tick" x="{x + bw / 2:.1f}" y="{H - 8}" text-anchor="middle">{yr}</text>')
    out.append(f'<line class="axis" x1="{L}" x2="{W - R}" y1="{T + ph}" y2="{T + ph}"/></svg>')
    rows = "".join(f"<tr><td>{y}</td><td>{v}</td></tr>" for y, v in zip(reversed(years), reversed(vals)))
    return (f'<figure class="chart-wrap"><figcaption>Papers per year <span>Select a bar to jump to that year.</span></figcaption>'
            f'<div class="chart-box">{"".join(out)}<div class="tip" hidden></div></div>'
            f'<details class="chart-table"><summary>Show as table</summary><table><thead><tr><th>Year</th><th>Papers</th></tr></thead><tbody>{rows}</tbody></table></details></figure>')


VIRIDIS = ["#440154", "#472d7b", "#3b528b", "#2c728e", "#21918c", "#28ae80", "#5ec962", "#addc30"]


def _lerp_hex(stops, t):
    t = max(0.0, min(1.0, t)) * (len(stops) - 1)
    i = min(int(t), len(stops) - 2); f = t - i
    a, b = stops[i], stops[i + 1]
    ch = [round(int(a[k:k + 2], 16) * (1 - f) + int(b[k:k + 2], 16) * f) for k in (1, 3, 5)]
    return "#" + "".join(f"{c:02x}" for c in ch)


def _traj_svg(w, h, n, seed, extra, foot, sw_scale=1.0):
    """Growth-curve fan: shared start at birth, diverging (sometimes bending) paths across development."""
    rnd = random.Random(seed)
    x0, y0, x1 = 24, h - foot - 14, w - 24
    top, bot = 14, h - foot - 36
    out = [f'<svg class="traj {extra}" viewBox="0 0 {w} {h}" aria-hidden="true">']
    stages = [(0.0, "Infancy"), (0.3, "Childhood"), (0.64, "Adolescence")]
    for t, label in stages:
        x = x0 + t * (x1 - x0)
        if t > 0:
            out.append(f'<line class="stage" x1="{x:.0f}" x2="{x:.0f}" y1="{top}" y2="{h - foot}"/>')
    out.append(f'<line class="base" x1="{x0}" x2="{x1}" y1="{h - foot}" y2="{h - foot}"/>')
    bend_ids = {3, 8, 11}
    for i in range(n):
        u = i / (n - 1)
        end = bot - (u ** 0.9) * (bot - top) + rnd.uniform(-8, 8)
        k = rnd.uniform(0.14, 0.3)            # early (infant) rise
        mid = rnd.uniform(0.62, 0.8)          # adolescent growth spurt
        mix = rnd.uniform(0.35, 0.6)
        dip = rnd.uniform(18, 34) if i in bend_ids else 0
        dc = rnd.uniform(0.32, 0.5)
        pts = []
        for s_ in range(0, 141):
            t = s_ / 140
            early = (1 - math.exp(-t / k)) / (1 - math.exp(-1 / k))
            spurt = 1 / (1 + math.exp(-(t - mid) * 13))
            spurt = (spurt - 1 / (1 + math.exp(mid * 13))) / (1 / (1 + math.exp(-(1 - mid) * 13)) - 1 / (1 + math.exp(mid * 13)))
            rise = mix * early + (1 - mix) * spurt
            y = y0 - (y0 - end) * rise + dip * math.exp(-((t - dc) / 0.11) ** 2)
            pts.append(f"{x0 + t * (x1 - x0):.1f},{y:.1f}")
        col = _lerp_hex(VIRIDIS, u)
        sw = round((3 if i in bend_ids else (2 if i % 2 == 0 else 1.4)) * sw_scale, 2)
        cls = "tr bend" if i in bend_ids else "tr"
        out.append(f'<path class="{cls}" pathLength="1" style="--c:{col};--d:{i * 60}ms;stroke-width:{sw}" d="M{" L".join(pts)}"/>')
    out.append(f'<circle class="origin" cx="{x0}" cy="{y0}" r="5"/>')
    out.append("</svg>")
    return "".join(out), stages


def trajectory_figure():
    lg, stages = _traj_svg(1200, 270, 14, 11, "traj-lg", 26)
    sm, _ = _traj_svg(600, 300, 10, 11, "traj-sm", 2, 0.8)
    labels = "".join(f'<span style="left:{t * 100:.0f}%">{lab}</span>' for t, lab in stages)
    return f'<div class="traj-wrap">{lg}{sm}<div class="stages">{labels}</div></div>'
