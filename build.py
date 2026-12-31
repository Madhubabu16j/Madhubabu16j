"""Builds the images used by README.md.

Run:  python build.py   -> writes every SVG in assets/

Each SVG is self-contained (no scripts, no web fonts, logos embedded) so GitHub
shows it through <img>. Motion is CSS only and turns off for reduced motion.
"""
import math
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
CALM = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"

THEMES = {
    "dark": dict(bg="#0D1117", panel="#161B22", line="#30363D", text="#E6EDF3",
                 muted="#8B949E", chip="#21262D", wash=".16"),
    "light": dict(bg="#FFFFFF", panel="#FFFFFF", line="#D0D7DE", text="#1F2328",
                  muted="#59636E", chip="#F6F8FA", wash=".10"),
}


def svg(w, h, title, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title><style>{style}{CALM}</style>{body}</svg>')


def grad(gid, a, b, x2=1, y2=1):
    return (f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')


# Logos redrawn as vectors (100x100 box) so they stay sharp at any size.
LOGOS = {
    "reachsight": """
      <defs>
        <linearGradient id="rbg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101820"/><stop offset="1" stop-color="#090D12"/></linearGradient>
        <radialGradient id="rgl" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#2EE6C5" stop-opacity=".45"/><stop offset="1" stop-color="#2EE6C5" stop-opacity="0"/></radialGradient>
        <linearGradient id="rln" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#EEF6F4"/><stop offset=".6" stop-color="#EEF6F4" stop-opacity=".9"/><stop offset="1" stop-color="#EEF6F4" stop-opacity=".2"/></linearGradient>
      </defs>
      <rect width="100" height="100" rx="22" fill="url(#rbg)"/>
      <path d="M12 50 C 30 14, 70 14, 88 50 C 70 86, 30 86, 12 50 Z" fill="none" stroke="#2EE6C5" stroke-width="4.5" stroke-linejoin="round"/>
      <circle cx="52" cy="50" r="17" fill="url(#rgl)"/>
      <line x1="6" y1="50" x2="46" y2="50" stroke="url(#rln)" stroke-width="3.2"/>
      <rect x="22" y="41.5" width="4" height="17" rx="2" fill="#1E786C"/>
      <rect x="29.5" y="41.5" width="4" height="17" rx="2" fill="#1E786C"/>
      <rect x="37" y="41.5" width="4" height="17" rx="2" fill="#1E786C"/>
      <circle cx="52" cy="50" r="7.6" fill="none" stroke="#EEF6F4" stroke-width="3.4"/>
      <circle cx="52" cy="50" r="4.6" fill="#2EE6C5"/>""",
    "cryptosunset": """
      <rect width="100" height="100" rx="22" fill="#2F6AF0"/>
      <g stroke="#FFFFFF" stroke-width="4.6" stroke-linecap="round" fill="none">
        <line x1="50" y1="14" x2="50" y2="28"/>
        <line x1="17.5" y1="28.5" x2="27.5" y2="38.5"/>
        <line x1="82.5" y1="28.5" x2="72.5" y2="38.5"/>
        <line x1="14" y1="69" x2="86" y2="69"/>
      </g>
      <path d="M27 69 A23 23 0 0 1 73 69 Z" fill="#FFFFFF"/>""",
}


def logo_svg(name, x, y, size):
    return f'<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 100 100">{LOGOS[name]}</svg>'


# ---------------------------------------------------------------- banner ---
# One file for both themes: a dark rounded card with transparent corners.
# Right side: the areas of cloud security around a shield, each in its colour.
AREAS = [("Identity", "#A371F7"), ("Network", "#58A6FF"), ("Data", "#F778BA"),
         ("Workloads", "#3FB950"), ("Posture", "#E3B341"), ("Threats", "#FF7B72")]


def banner():
    W, H = 1280, 380
    cx, cy, R = 1000, 190, 140
    style = f"""
    .s{{font-family:{SANS}}}
    .name{{font-size:82px;font-weight:800;letter-spacing:-.02em}}
    .role{{font-size:28px;font-weight:700}}
    .a1,.a2,.a3{{animation:up .7s cubic-bezier(.2,.8,.2,1) backwards}} .a2{{animation-delay:.15s}} .a3{{animation-delay:.3s}}
    .ring{{fill:none;stroke:url(#rg);stroke-width:3;stroke-dasharray:10 12;animation:flow 1.6s linear infinite}}
    .spoke{{stroke-width:1.5;stroke-dasharray:3 5;opacity:.55}}
    .lbl{{font-size:14px;font-weight:700}}
    .halo{{animation:glow 6s ease-in-out infinite;opacity:0}}
    .ctx{{fill:#FFFFFF;font-size:16px;font-weight:800}}
    .sub{{fill:#9FB3C8;font-size:12px}}
    .spin{{animation:spin 8s linear infinite;transform-origin:{cx}px {cy}px}}
    .beat{{animation:beat 2.4s ease-in-out infinite;transform-origin:{cx}px {cy - 8}px}}
    @keyframes up{{from{{opacity:0;transform:translateY(12px)}}}}
    @keyframes flow{{to{{stroke-dashoffset:-44}}}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    @keyframes glow{{0%,100%{{opacity:0}}8%{{opacity:.9}}20%{{opacity:0}}}}
    @keyframes beat{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.06)}}}}
    """
    nodes = ""
    for i, (label, col) in enumerate(AREAS):
        ang = -90 + i * 360 / len(AREAS)
        x = cx + R * math.cos(math.radians(ang))
        y = cy + R * math.sin(math.radians(ang))
        w = 26 + len(label) * 8.8
        delay = i * 8 / len(AREAS)
        nodes += (f'<line class="spoke" x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{col}"/>'
                  f'<rect class="halo" style="animation-delay:{delay:.2f}s" x="{x - w/2 - 6:.1f}" y="{y - 23:.1f}" '
                  f'width="{w + 12:.1f}" height="46" rx="15" fill="{col}" fill-opacity=".25"/>'
                  f'<rect x="{x - w/2:.1f}" y="{y - 17:.1f}" width="{w:.1f}" height="34" rx="11" fill="#0F1530"/>'
                  f'<rect x="{x - w/2:.1f}" y="{y - 17:.1f}" width="{w:.1f}" height="34" rx="11" '
                  f'fill="{col}" fill-opacity=".18" stroke="{col}" stroke-width="2"/>'
                  f'<text class="s lbl" x="{x:.1f}" y="{y + 5:.1f}" text-anchor="middle" fill="{col}">{label}</text>')
    shield = f"M{cx} {cy-44} l32 12 v20 c0 22 -14 37 -32 44 c-18 -7 -32 -22 -32 -44 v-20 z"
    body = f"""
    <defs>
      <clipPath id="c"><rect width="{W}" height="{H}" rx="18"/></clipPath>
      {grad("bg", "#0B1026", "#0D1117")}
      {grad("nm", "#FFFFFF", "#9CC7FF", 1, 0)}
      {grad("rl", "#39D0B8", "#58A6FF", 1, 0)}
      {grad("rg", "#A371F7", "#39D0B8")}
      {grad("sh", "#58A6FF", "#A371F7")}
      <radialGradient id="g1" cx=".8" cy=".5" r=".42"><stop offset="0" stop-color="#1F6FEB" stop-opacity=".35"/><stop offset="1" stop-color="#1F6FEB" stop-opacity="0"/></radialGradient>
      <radialGradient id="g2" cx=".12" cy="1" r=".5"><stop offset="0" stop-color="#A371F7" stop-opacity=".28"/><stop offset="1" stop-color="#A371F7" stop-opacity="0"/></radialGradient>
      <radialGradient id="g3" cx=".45" cy="0" r=".4"><stop offset="0" stop-color="#39D0B8" stop-opacity=".16"/><stop offset="1" stop-color="#39D0B8" stop-opacity="0"/></radialGradient>
    </defs>
    <g clip-path="url(#c)">
      <rect width="{W}" height="{H}" fill="url(#bg)"/>
      <rect width="{W}" height="{H}" fill="url(#g1)"/>
      <rect width="{W}" height="{H}" fill="url(#g2)"/>
      <rect width="{W}" height="{H}" fill="url(#g3)"/>
      <circle class="ring" cx="{cx}" cy="{cy}" r="{R}"/>
      <g class="spin"><circle cx="{cx}" cy="{cy - R}" r="7" fill="#FFFFFF"/></g>
      {nodes}
      <g class="beat"><path d="{shield}" fill="url(#sh)"/>
      <path d="M{cx-13} {cy-6} l9 9 l17 -18" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>
      <text class="s ctx" x="{cx}" y="{cy + 50}" text-anchor="middle">Cloud security</text>
      <text class="s sub" x="{cx}" y="{cy + 67}" text-anchor="middle">Azure · Google Cloud · AWS</text>
      <text class="s name a1" x="66" y="185" fill="url(#nm)">Madhu Babu</text>
      <text class="s role a2" x="70" y="236" fill="url(#rl)">Senior Cloud Security Engineer</text>
      <g class="a3">
        <rect x="70" y="262" width="74" height="6" rx="3" fill="#A371F7"/>
        <rect x="150" y="262" width="40" height="6" rx="3" fill="#58A6FF"/>
        <rect x="196" y="262" width="22" height="6" rx="3" fill="#39D0B8"/>
      </g>
    </g>"""
    return svg(W, H, "Madhu Babu, Senior Cloud Security Engineer", style, body)


# --------------------------------------------------------------- buttons ---
# Same colours in both themes, so one file each.
def button(label, icon, a, b):
    W, H = 210, 52
    style = f".s{{font-family:{SANS}}} .t{{fill:#FFFFFF;font-size:18px;font-weight:800}}"
    body = (f'<defs>{grad("b", a, b, 1, 0)}</defs>'
            f'<rect width="{W}" height="{H}" rx="14" fill="url(#b)"/>'
            f'<g transform="translate(28 15) scale(.92)" fill="#FFFFFF">{icon}</g>'
            f'<text class="s t" x="{W/2 + 14}" y="33" text-anchor="middle">{label}</text>')
    return svg(W, H, label, style, body)


ICON_WEB = ('<path d="M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20zm6.9 6h-3a15.7 15.7 0 0 0-1.4-3.6A8 8 0 0 1 18.9 8z'
            'M12 4c.8 1.2 1.5 2.5 1.9 4h-3.8c.4-1.5 1.1-2.8 1.9-4zM4.3 14a8.2 8.2 0 0 1 0-4h3.4a16.5 16.5 0 0 0 0 4H4.3z'
            'm.8 2h3a15.7 15.7 0 0 0 1.4 3.6A8 8 0 0 1 5.1 16zm3-8h-3a8 8 0 0 1 4.4-3.6C8.9 5.5 8.4 6.7 8.1 8zM12 20'
            'c-.8-1.2-1.5-2.5-1.9-4h3.8c-.4 1.5-1.1 2.8-1.9 4zm2.3-6H9.7a14.7 14.7 0 0 1 0-4h4.6a14.7 14.7 0 0 1 0 4z'
            'm.3 5.6c.6-1.1 1.1-2.3 1.4-3.6h3a8 8 0 0 1-4.4 3.6zm1.7-5.6a16.5 16.5 0 0 0 0-4h3.4a8.2 8.2 0 0 1 0 4h-3.4z"/>')
ICON_IN = ('<path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.85 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41'
           'v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13'
           ' 2.06 2.06 0 0 1 0 4.13zM7.12 20.45H3.56V9h3.56v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79'
           ' 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z"/>')


# ----------------------------------------------------------------- cards ---
TOOLS = {
    "reachsight": dict(
        name="ReachSight", kind="Attack path analysis · AWS · Azure · Google Cloud",
        colors=("#14B8A6", "#3B82F6"),
        lines=["Shows which servers the internet can actually reach, AI workloads first,",
               "and names the one rule that closes each path."],
        facts=[("1,000,000", "networks cross-checked"), ("0", "disagreements"), ("12 / 12", "planted bugs caught")],
        chips=["Python", "Offline", "Read-only", "Terraform plans"]),
    "cryptosunset": dict(
        name="CryptoSunset", kind="Post-quantum readiness · Certificates",
        colors=("#F59E0B", "#EF4444"),
        lines=["Finds the certificates that normal renewal won't move to post-quantum",
               "cryptography before NIST's 2035 deadline, and what to fix first."],
        facts=[("1,003,520", "certificates checked"), ("0", "differences vs OpenSSL"), ("6", "sources: clouds, K8s, Windows")],
        chips=["Python", "Offline", "Never opens private keys", "MIT"]),
}


def card(key, theme):
    t, c = TOOLS[key], THEMES[theme]
    a, b = t["colors"]
    W, H = 1280, 300
    style = f"""
    .s{{font-family:{SANS}}}
    .nm{{fill:{c['text']};font-size:34px;font-weight:800}}
    .kd{{font-size:15px;font-weight:700}}
    .tx{{fill:{c['muted']};font-size:18px}}
    .big{{font-size:30px;font-weight:800}}
    .sm{{fill:{c['muted']};font-size:13.5px}}
    .ch{{font-size:13px;font-weight:600}}
    .in{{animation:up .6s cubic-bezier(.2,.8,.2,1) backwards}}
    .f1{{animation-delay:.15s}} .f2{{animation-delay:.3s}} .f3{{animation-delay:.45s}}
    @keyframes up{{from{{opacity:0;transform:translateY(10px)}}}}
    """
    facts = ""
    for i, (big, small) in enumerate(t["facts"]):
        y = 76 + i * 72
        facts += (f'<g class="in f{i+1}"><text class="s big" x="870" y="{y}" fill="url(#tg)">{escape(big)}</text>'
                  f'<text class="s sm" x="870" y="{y+22}">{escape(small)}</text></g>')
    chips, cx = "", 180
    for ch in t["chips"]:
        w = 20 + len(ch) * 7.6
        chips += (f'<rect x="{cx}" y="228" width="{w:.0f}" height="30" rx="15" fill="{a}" fill-opacity="{c["wash"]}" stroke="{a}" stroke-opacity=".5"/>'
                  f'<text class="s ch" x="{cx + w/2:.0f}" y="248" text-anchor="middle" fill="{c["text"]}">{escape(ch)}</text>')
        cx += w + 10
    lines = "".join(f'<text class="s tx" x="180" y="{148 + i*28}">{escape(l)}</text>' for i, l in enumerate(t["lines"]))
    body = f"""
    <defs>
      {grad("tg", a, b, 1, 0)}
      <radialGradient id="wash" cx="0" cy="0" r="1"><stop offset="0" stop-color="{a}" stop-opacity="{c['wash']}"/><stop offset=".6" stop-color="{b}" stop-opacity="0"/></radialGradient>
      <radialGradient id="wash2" cx="1" cy="1" r=".7"><stop offset="0" stop-color="{b}" stop-opacity="{c['wash']}"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient>
      <clipPath id="cc"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16"/></clipPath>
    </defs>
    <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{c['panel']}"/>
    <g clip-path="url(#cc)">
      <rect width="{W}" height="{H}" fill="url(#wash)"/>
      <rect width="{W}" height="{H}" fill="url(#wash2)"/>
      <rect width="{W}" height="6" fill="url(#tg)"/>
    </g>
    <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="none" stroke="{c['line']}" stroke-width="2"/>
    <line x1="830" y1="40" x2="830" y2="{H-40}" stroke="{c['line']}" stroke-width="2"/>
    {logo_svg(key, 48, 48, 104)}
    <text class="s kd" x="180" y="68" fill="url(#tg)">{escape(t['kind'])}</text>
    <text class="s nm" x="180" y="108">{escape(t['name'])}</text>
    {lines}{chips}{facts}"""
    return svg(W, H, f"{t['name']}: {' '.join(t['lines'])}", style, body)


# ----------------------------------------------------------------- certs ---
CERTS = [
    ("SC-500", "Cloud and AI Security", "Engineer Associate", "2026", ("#A371F7", "#3B82F6")),
    ("GH-500", "GitHub Advanced", "Security", "2026", ("#2DA44E", "#14B8A6")),
    ("AZ-104", "Azure Administrator", "Associate", "2024", ("#0078D4", "#38BDF8")),
    ("AZ-900", "Azure", "Fundamentals", "2023", ("#F59E0B", "#EC4899")),
]


def certs(theme):
    c = THEMES[theme]
    W, H = 1280, 210
    style = f"""
    .s{{font-family:{SANS}}}
    .hd{{fill:{c['text']};font-size:20px;font-weight:800}}
    .code{{fill:#FFFFFF;font-size:13px;font-weight:800}}
    .n{{fill:{c['text']};font-size:15px;font-weight:600}}
    .y{{fill:{c['muted']};font-size:13px}}
    .in{{animation:up .6s cubic-bezier(.2,.8,.2,1) backwards}}
    @keyframes up{{from{{opacity:0;transform:translateY(10px)}}}}
    """
    defs, tiles = "", ""
    tw, gap, x0 = 288, 16, 40
    for i, (code, l1, l2, yr, (a, b)) in enumerate(CERTS):
        defs += grad(f"h{i}", a, b)
        x = x0 + i * (tw + gap)
        hx, hy = x + 54, 127
        hexp = " ".join(f"{hx + 38*math.cos(math.radians(d)):.1f},{hy + 38*math.sin(math.radians(d)):.1f}"
                        for d in range(30, 390, 60))
        tiles += f"""<g class="in" style="animation-delay:{i*.12:.2f}s">
        <rect x="{x}" y="68" width="{tw}" height="118" rx="14" fill="{c['bg']}" stroke="{c['line']}" stroke-width="2"/>
        <rect x="{x + 14}" y="68" width="{tw - 28}" height="4" rx="2" fill="url(#h{i})"/>
        <polygon points="{hexp}" fill="url(#h{i})"/>
        <text class="s code" x="{hx}" y="{hy + 5}" text-anchor="middle">{code}</text>
        <text class="s n" x="{x + 104}" y="112">{escape(l1)}</text>
        <text class="s n" x="{x + 104}" y="132">{escape(l2)}</text>
        <text class="s y" x="{x + 104}" y="156">Microsoft · {yr}</text></g>"""
    body = f"""
    <defs>{defs}</defs>
    <rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="{c['panel']}" stroke="{c['line']}" stroke-width="2"/>
    <text class="s hd" x="40" y="46">Certifications</text>
    {tiles}"""
    return svg(W, H, "Certifications: SC-500 Cloud and AI Security Engineer Associate, GitHub Advanced Security, "
               "AZ-104 Azure Administrator Associate, AZ-900 Azure Fundamentals", style, body)


if __name__ == "__main__":
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    (ASSETS / "banner.svg").write_text(banner(), encoding="utf-8")
    (ASSETS / "btn-portfolio.svg").write_text(button("Portfolio", ICON_WEB, "#14B8A6", "#3B82F6"), encoding="utf-8")
    (ASSETS / "btn-linkedin.svg").write_text(button("LinkedIn", ICON_IN, "#0A66C2", "#7C3AED"), encoding="utf-8")
    for theme in THEMES:
        (ASSETS / f"certs-{theme}.svg").write_text(certs(theme), encoding="utf-8")
        for key in TOOLS:
            (ASSETS / f"card-{key}-{theme}.svg").write_text(card(key, theme), encoding="utf-8")
    print("wrote", sorted(p.name for p in ASSETS.glob("*.svg")))
