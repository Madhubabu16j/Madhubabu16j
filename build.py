"""Builds the images used by README.md.

Run:  python build.py   -> writes every SVG in assets/

Each SVG is self-contained (no scripts, no web fonts; logos drawn as vectors,
screenshots embedded) so GitHub shows it through <img>. Every image carries its
own colourful background, so it looks the same in GitHub's light and dark mode.
Motion is CSS only and turns off for reduced motion.
"""
import base64
import math
from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
CALM = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def svg(w, h, title, style, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">'
            f'<title>{escape(title)}</title><style>{style}{CALM}</style>{body}</svg>')


def grad(gid, stops, x2=1, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def glow(gid, cx, cy, r, color, op):
    return (f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{color}" '
            f'stop-opacity="{op}"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')


def jpg(name):
    return "data:image/jpeg;base64," + base64.b64encode((ASSETS / "shots" / name).read_bytes()).decode()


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
AREAS = [("Identity", "#C4B5FD"), ("Network", "#93C5FD"), ("Data", "#F9A8D4"),
         ("Workloads", "#86EFAC"), ("Posture", "#FDE68A"), ("Threats", "#FCA5A5")]


def banner():
    W, H = 1280, 250
    cx, cy, R = 1040, 125, 140
    style = f"""
    .s{{font-family:{SANS}}}
    .name{{fill:#FFFFFF;font-size:50px;font-weight:600;letter-spacing:-.01em}}
    .role{{fill:#E0E7FF;font-size:20px;font-weight:400}}
    .a1,.a2,.a3{{animation:up .7s cubic-bezier(.2,.8,.2,1) backwards}} .a2{{animation-delay:.15s}} .a3{{animation-delay:.3s}}
    .ring{{fill:none;stroke:#FFFFFF;stroke-opacity:.55;stroke-width:3;stroke-dasharray:10 12;animation:flow 1.6s linear infinite}}
    .lbl{{font-size:15px;font-weight:600;fill:#1E1B4B}}
    .halo{{animation:glow 6s ease-in-out infinite;opacity:0}}
    .ctx{{fill:#FFFFFF;font-size:17px;font-weight:600}}
    .sub{{fill:#E0E7FF;font-size:13px}}
    .spin{{animation:spin 8s linear infinite;transform-origin:{cx}px {cy}px}}
    .beat{{animation:beat 2.4s ease-in-out infinite;transform-origin:{cx}px {cy - 8}px}}
    @keyframes up{{from{{opacity:0;transform:translateY(12px)}}}}
    @keyframes flow{{to{{stroke-dashoffset:-44}}}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    @keyframes glow{{0%,100%{{opacity:0}}8%{{opacity:1}}20%{{opacity:0}}}}
    @keyframes beat{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.06)}}}}
    """
    nodes = ""
    for i, (label, col) in enumerate(AREAS):
        ang = -90 + i * 60
        x = cx + R * math.cos(math.radians(ang))
        y = cy + R * math.sin(math.radians(ang))
        w = 30 + len(label) * 9.2
        nodes += (f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="#FFFFFF" stroke-opacity=".3" stroke-width="1.5" stroke-dasharray="3 5"/>'
                  f'<rect class="halo" style="animation-delay:{i * 8 / 6:.2f}s" x="{x - w/2 - 7:.1f}" y="{y - 21:.1f}" '
                  f'width="{w + 14:.1f}" height="42" rx="16" fill="#FFFFFF" fill-opacity=".45"/>'
                  f'<rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w:.1f}" height="28" rx="10" fill="{col}"/>'
                  f'<text class="s lbl" x="{x:.1f}" y="{y + 4.5:.1f}" text-anchor="middle">{label}</text>')
    shield = f"M{cx} {cy-46} l34 13 v21 c0 23 -15 39 -34 46 c-19 -7 -34 -23 -34 -46 v-21 z"
    body = f"""
    <defs>
      <clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
      {grad("bg", [(0, "#4C1D95"), (.5, "#3730A3"), (1, "#0E7490")])}
      {glow("g1", .85, .45, .45, "#22D3EE", .45)}
      {glow("g2", .1, 1, .55, "#EC4899", .45)}
      {glow("g3", .45, 0, .4, "#A78BFA", .5)}
      {grad("sh", [(0, "#FFFFFF"), (1, "#C7D2FE")])}
    </defs>
    <g clip-path="url(#c)">
      <rect width="{W}" height="{H}" fill="url(#bg)"/>
      <rect width="{W}" height="{H}" fill="url(#g1)"/>
      <rect width="{W}" height="{H}" fill="url(#g2)"/>
      <rect width="{W}" height="{H}" fill="url(#g3)"/>
      <g transform="translate({cx} {cy}) scale(.72) translate({-cx} {-cy})"><circle class="ring" cx="{cx}" cy="{cy}" r="{R}"/>
      <g class="spin"><circle cx="{cx}" cy="{cy - R}" r="8" fill="#FFFFFF"/></g>
      {nodes}
      <g class="beat"><path d="{shield}" fill="url(#sh)"/>
      <path d="M{cx-14} {cy-6} l10 10 l18 -19" fill="none" stroke="#4338CA" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/></g>
      <text class="s ctx" x="{cx}" y="{cy + 54}" text-anchor="middle">Cloud security</text>
      </g>
      <text class="s name a1" x="60" y="122">Madhu Babu</text>
      <text class="s role a2" x="62" y="160">Senior Cloud Security Engineer</text>
      <g class="a3">
        <rect x="70" y="182" width="56" height="4" rx="2.5" fill="#F9A8D4"/>
        <rect x="124" y="182" width="30" height="4" rx="2.5" fill="#FDE68A"/>
        <rect x="162" y="182" width="18" height="4" rx="2.5" fill="#86EFAC"/>
      </g>
    </g>"""
    return svg(W, H, "Madhu Babu, Senior Cloud Security Engineer", style, body)


# --------------------------------------------------------------- buttons ---
def button(label, icon, a, b, W=170):
    H = 40
    style = f".s{{font-family:{SANS}}} .t{{fill:#FFFFFF;font-size:15px;font-weight:500}}"
    body = (f'<defs>{grad("b", [(0, a), (1, b)], 1, 0)}</defs>'
            f'<rect width="{W}" height="{H}" rx="20" fill="url(#b)"/>'
            f'<g transform="translate(22 12) scale(.66)" fill="#FFFFFF">{icon}</g>'
            f'<text class="s t" x="{W/2 + 10}" y="25.5" text-anchor="middle">{label}</text>')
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
ICON_GH = ('<path d="M12 .3a12 12 0 0 0-3.8 23.4c.6.1.8-.3.8-.6v-2c-3.3.7-4-1.6-4-1.6-.6-1.4-1.4-1.8-1.4-1.8-1-.7.1-.7'
           '.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.8 1.3 3.5 1 .1-.8.4-1.3.7-1.6-2.7-.3-5.5-1.3-5.5-5.9 0-1.3.5-2.4 1.2-3.2'
           '-.1-.3-.5-1.5.1-3.2 0 0 1-.3 3.3 1.2a11.5 11.5 0 0 1 6 0C17.3 4.6 18.3 5 18.3 5c.7 1.7.3 2.9.1 3.2.8.8 1.2'
           ' 1.9 1.2 3.2 0 4.6-2.8 5.6-5.5 5.9.4.4.8 1.1.8 2.2v3.3c0 .3.2.7.8.6A12 12 0 0 0 12 .3"/>')


# ----------------------------------------------------------------- tools ---
TOOLS = {
    "reachsight": dict(
        name="ReachSight", num="Tool 1 of 2",
        tagline=["Which servers can the internet", "actually reach?"],
        bg=[(0, "#042F2E"), (.55, "#0F3B57"), (1, "#1E1B4B")], accent="#2EE6C5", glow2="#3B82F6",
        shot="reachsight.jpg", shot_title="ReachSight",
        points=[("Every internet-facing resource", "VMs, load balancers, gateways, port-forwards"),
                ("Traced gate by gate", "routes, peering, firewalls, NSGs, security groups"),
                ("The one rule that closes it", "proven by re-running the analysis without it"),
                ("AI agent escape routes", "where a prompt-injected agent could send data")],
        foot="AWS · Azure · Google Cloud · 1,000,000 networks cross-checked, 0 disagreements"),
    "cryptosunset": dict(
        name="CryptoSunset", num="Tool 2 of 2",
        tagline=["Which certificates won't be", "post-quantum ready by 2035?"],
        bg=[(0, "#1E1B4B"), (.45, "#6D28D9"), (.8, "#DB2777"), (1, "#F97316")], accent="#FDBA74", glow2="#FACC15",
        shot="cryptosunset.jpg", shot_title="CryptoSunset",
        points=[("What expiry dashboards miss", "25-year CAs, renewals that kept the old key"),
                ("A clear fix-first order", "what to replace now, what needs a decision"),
                ("Reads every source", "AWS, Azure Key Vault, Google Cloud, Kubernetes, Windows"),
                ("Never touches a private key", "offline and read-only")],
        foot="1,003,520 real certificates checked against OpenSSL · 0 differences"),
}


def tool_card(key):
    t = TOOLS[key]
    W, H = 1280, 300
    ac = t["accent"]
    style = f"""
    .s{{font-family:{SANS}}} .m{{font-family:{MONO}}}
    .num{{fill:{ac};font-size:13px;font-weight:600;letter-spacing:.08em}}
    .nm{{fill:#FFFFFF;font-size:32px;font-weight:600}}
    .tg{{fill:#E2E8F0;font-size:17px;font-weight:400}}
    .pl{{fill:#FFFFFF;font-size:15px;font-weight:500}}
    .pd{{fill:#CBD5E1;font-size:12.5px}}
    .ft{{fill:#CBD5E1;font-size:12px}}
    .wt{{fill:#94A3B8;font-size:13px}}
    .in{{animation:up .6s cubic-bezier(.2,.8,.2,1) backwards}}
    .p1{{animation-delay:.1s}} .p2{{animation-delay:.2s}} .p3{{animation-delay:.3s}} .p4{{animation-delay:.4s}}
    .win{{animation:rise .9s cubic-bezier(.2,.8,.2,1) .2s backwards}}
    @keyframes up{{from{{opacity:0;transform:translateY(10px)}}}}
    @keyframes rise{{from{{opacity:0;transform:translateY(24px)}}}}
    """
    points = ""
    for i, (lead, det) in enumerate(t["points"][:3]):
        y = 148 + i * 40
        points += (f'<g class="in p{i+1}"><rect x="40" y="{y - 13}" width="16" height="16" rx="5" fill="{ac}"/>'
                   f'<path d="M44 {y - 5} l3 3 l6 -7" fill="none" stroke="#0F172A" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text class="s pl" x="66" y="{y}">{escape(lead)}</text>'
                   f'<text class="s pd" x="66" y="{y + 16}">{escape(det)}</text></g>')
    # screenshot window, right side
    wx, wy, ww = 840, 14, 400
    sh = round(ww * 860 / 1400)  # both screenshots stored at ~1400 wide, ratio kept
    if key == "cryptosunset":
        sh = round(ww * 892 / 1400)
    bar = 24
    win = f"""<g class="win">
      <rect x="{wx + 10}" y="{wy + 16}" width="{ww}" height="{sh + bar}" rx="14" fill="#000000" fill-opacity=".35"/>
      <clipPath id="wc"><rect x="{wx}" y="{wy}" width="{ww}" height="{sh + bar}" rx="14"/></clipPath>
      <g clip-path="url(#wc)">
        <rect x="{wx}" y="{wy}" width="{ww}" height="{bar}" fill="#1F2937"/>
        <circle cx="{wx + 22}" cy="{wy + 14}" r="5" fill="#FF5F57"/><circle cx="{wx + 36}" cy="{wy + 14}" r="5" fill="#FEBC2E"/>
        <circle cx="{wx + 52}" cy="{wy + 14}" r="5" fill="#28C840"/>
        <text class="s wt" x="{wx + ww/2}" y="{wy + 18}" text-anchor="middle">{t['shot_title']}</text>
        <image href="{jpg(t['shot'])}" x="{wx}" y="{wy + bar}" width="{ww}" height="{sh}" preserveAspectRatio="xMidYMin slice"/>
      </g>
      <rect x="{wx}" y="{wy}" width="{ww}" height="{sh + bar}" rx="14" fill="none" stroke="#FFFFFF" stroke-opacity=".25" stroke-width="1.5"/>
    </g>"""
    body = f"""
    <defs>
      <clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
      {grad("bg", t["bg"])}
      {glow("g1", .9, .1, .5, t["glow2"], .35)}
      {glow("g2", 0, 1, .5, ac, .25)}
    </defs>
    <g clip-path="url(#c)">
      <rect width="{W}" height="{H}" fill="url(#bg)"/>
      <rect width="{W}" height="{H}" fill="url(#g1)"/>
      <rect width="{W}" height="{H}" fill="url(#g2)"/>
      {win}
      {logo_svg(key, 40, 26, 42)}
      <text class="s num" x="94" y="40">{t['num'].upper()}</text>
      <text class="s nm" x="92" y="68">{t['name']}</text>
      <text class="s tg" x="40" y="106">{escape(t['tagline'][0] + ' ' + t['tagline'][1])}</text>
      {points}
      <text class="m ft" x="40" y="276">{escape(t['foot'])}</text>
    </g>"""
    return svg(W, H, f"{t['name']}: {' '.join(t['tagline'])}", style, body)


# ----------------------------------------------------------------- certs ---
CERTS = [
    ("SC-500", "Cloud and AI Security", "Engineer Associate", "2026", ("#A78BFA", "#6366F1")),
    ("GH-500", "GitHub Advanced", "Security", "2026", ("#4ADE80", "#14B8A6")),
    ("AZ-104", "Azure Administrator", "Associate", "2024", ("#38BDF8", "#2563EB")),
    ("AZ-900", "Azure", "Fundamentals", "2023", ("#FBBF24", "#F472B6")),
]


def certs():
    W, H = 1280, 180
    style = f"""
    .s{{font-family:{SANS}}}
    .hd{{fill:#FFFFFF;font-size:18px;font-weight:500}}
    .code{{fill:#FFFFFF;font-size:11px;font-weight:600}}
    .n{{fill:#FFFFFF;font-size:14.5px;font-weight:400}}
    .y{{fill:#C7D2FE;font-size:13.5px}}
    .in{{animation:up .6s cubic-bezier(.2,.8,.2,1) backwards}}
    @keyframes up{{from{{opacity:0;transform:translateY(10px)}}}}
    """
    defs, tiles = "", ""
    tw, gap, x0 = 288, 16, 40
    for i, (code, l1, l2, yr, (a, b)) in enumerate(CERTS):
        defs += grad(f"h{i}", [(0, a), (1, b)])
        x = x0 + i * (tw + gap)
        hx, hy = x + 48, 114
        hexp = " ".join(f"{hx + 30*math.cos(math.radians(d)):.1f},{hy + 30*math.sin(math.radians(d)):.1f}"
                        for d in range(30, 390, 60))
        tiles += f"""<g class="in" style="animation-delay:{i*.12:.2f}s">
        <rect x="{x}" y="62" width="{tw}" height="104" rx="16" fill="#FFFFFF" fill-opacity=".1" stroke="#FFFFFF" stroke-opacity=".22"/>
        <polygon points="{hexp}" fill="url(#h{i})"/>
        <text class="s code" x="{hx}" y="{hy + 5}" text-anchor="middle">{code}</text>
        <text class="s n" x="{x + 90}" y="104">{escape(l1)}</text>
        <text class="s n" x="{x + 90}" y="123">{escape(l2)}</text>
        <text class="s y" x="{x + 90}" y="145">Microsoft · {yr}</text></g>"""
    body = f"""
    <defs>{defs}
      <clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
      {grad("bg", [(0, "#1E3A8A"), (.6, "#4338CA"), (1, "#7E22CE")])}
      {glow("g1", 1, 0, .5, "#22D3EE", .35)}
    </defs>
    <g clip-path="url(#c)">
      <rect width="{W}" height="{H}" fill="url(#bg)"/><rect width="{W}" height="{H}" fill="url(#g1)"/>
      <text class="s hd" x="40" y="42">Certifications</text>
      {tiles}
    </g>"""
    return svg(W, H, "Certifications: SC-500 Cloud and AI Security Engineer Associate, GitHub Advanced Security, "
               "AZ-104 Azure Administrator Associate, AZ-900 Azure Fundamentals", style, body)


if __name__ == "__main__":
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    out = {
        "banner.svg": banner(),
        "certs.svg": certs(),
        "card-reachsight.svg": tool_card("reachsight"),
        "card-cryptosunset.svg": tool_card("cryptosunset"),
        "btn-portfolio.svg": button("Portfolio", ICON_WEB, "#14B8A6", "#3B82F6"),
        "btn-linkedin.svg": button("LinkedIn", ICON_IN, "#0A66C2", "#7C3AED"),
        "btn-reachsight-web.svg": button("Website", ICON_WEB, "#14B8A6", "#0EA5E9", 150),
        "btn-reachsight-code.svg": button("Code", ICON_GH, "#334155", "#0F172A", 130),
        "btn-cryptosunset-web.svg": button("Website", ICON_WEB, "#F97316", "#DB2777", 150),
        "btn-cryptosunset-code.svg": button("Code", ICON_GH, "#334155", "#0F172A", 130),
    }
    for name, text in out.items():
        (ASSETS / name).write_text(text, encoding="utf-8")
    print("wrote", sorted(out))
