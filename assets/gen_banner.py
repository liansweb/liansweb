# Generates header-light.svg / header-dark.svg for the liansweb profile README.
SERIF = "'Noto Serif CJK SC','Source Han Serif SC','Songti SC','STSong',serif"
SANS  = "'Noto Sans CJK SC','PingFang SC','Microsoft YaHei',sans-serif"
MONO  = "ui-monospace,'SFMono-Regular','SF Mono',Menlo,Consolas,'Noto Sans Mono CJK SC',monospace"

THEMES = {
 "light": dict(bg="#FFFFFF", border="#D0D7DE", ink="#1F2328", muted="#59636E", faint="#8C959F", accent="#1A7F37", grid="#1F2328", grid_op="0.05"),
 "dark":  dict(bg="#0D1117", border="#30363D", ink="#E6EDF3", muted="#9198A1", faint="#6E7681", accent="#3FB950", grid="#E6EDF3", grid_op="0.06"),
}

def banner(t):
    c = THEMES[t]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="300" viewBox="0 0 1200 300" role="img" aria-label="李安 · liansweb — 有限生命，无限价值。">
  <title>李安 · liansweb</title>
  <defs>
    <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
      <circle cx="1.2" cy="1.2" r="1.2" fill="{c['grid']}" fill-opacity="{c['grid_op']}"/>
    </pattern>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#fff" stop-opacity="0"/>
      <stop offset="0.45" stop-color="#fff" stop-opacity="0"/>
      <stop offset="1" stop-color="#fff" stop-opacity="1"/>
    </linearGradient>
    <mask id="fadeMask"><rect width="1200" height="300" fill="url(#fade)"/></mask>
  </defs>

  <rect x="0.5" y="0.5" width="1199" height="299" rx="14" fill="{c['bg']}" stroke="{c['border']}"/>
  <rect x="1" y="1" width="1198" height="298" rx="14" fill="url(#dots)" mask="url(#fadeMask)"/>

  <!-- left: identity -->
  <text x="80" y="96" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{c['accent']}">github.com/liansweb</text>
  <text x="76" y="190" font-family="{SERIF}" font-size="84" font-weight="600" letter-spacing="14" fill="{c['ink']}">李安</text>
  <rect x="80" y="214" width="44" height="3" rx="1.5" fill="{c['accent']}"/>
  <text x="80" y="258" font-family="{SERIF}" font-size="26" letter-spacing="6" fill="{c['muted']}">有限生命，无限价值。</text>

  <!-- right: quiet terminal motif (prompt → cursor) -->
  <g font-family="{MONO}" font-size="17">
    <text x="905" y="118" fill="{c['faint']}"><tspan fill="{c['accent']}">~</tspan> $ whoami</text>
    <text x="905" y="150" fill="{c['muted']}">liansweb</text>
    <text x="905" y="196" fill="{c['faint']}"><tspan fill="{c['accent']}">~</tspan> $ <tspan fill="{c['accent']}">&#9608;</tspan></text>
  </g>
</svg>
'''

for t in THEMES:
    open(f"header-{t}.svg","w").write(banner(t))
print("ok")
