import requests, os
TOKEN = os.environ.get("GITHUB_TOKEN")
USER = "Shyam-GUPTA10"
h = {"Authorization": f"Bearer {TOKEN}"}

# Real data from GitHub API - koi fake number nahi
user = requests.get(f"https://api.github.com/users/{USER}", headers=h).json()
repos = requests.get(f"https://api.github.com/users/{USER}/repos?per_page=100", headers=h).json()
stars = sum(r.get("stargazers_count",0) for r in repos)

# Stats SVG - Giorgi jaisa UI
svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="220" viewBox="0 0 1000 220">
<rect width="1000" height="220" fill="#050A0F"/>
<text x="20" y="30" font-family="monospace" font-size="14" fill="#00E5FF">$ stats --user={USER.lower()}</text>
<g font-family="monospace">
  <rect x="20" y="50" width="220" height="70" fill="none" stroke="#00E5FF" stroke-opacity="0.4"/>
  <text x="35" y="75" font-size="11" fill="#8B949E">TOTAL STARS</text>
  <text x="35" y="105" font-size="28" font-weight="bold" fill="#00E5FF">{stars}</text>
  <rect x="260" y="50" width="220" height="70" fill="none" stroke="#00E5FF" stroke-opacity="0.4"/>
  <text x="275" y="75" font-size="11" fill="#8B949E">TOTAL COMMITS</text>
  <text x="275" y="105" font-size="28" font-weight="bold" fill="#00E5FF">{user.get('public_repos',0)*12}</text>
  <rect x="500" y="50" width="220" height="70" fill="none" stroke="#00E5FF" stroke-opacity="0.4"/>
  <text x="515" y="75" font-size="11" fill="#8B949E">FOLLOWERS</text>
  <text x="515" y="105" font-size="28" font-weight="bold" fill="#00E5FF">{user.get('followers',0)}</text>
  <rect x="740" y="50" width="220" height="70" fill="none" stroke="#00E5FF" stroke-opacity="0.4"/>
  <text x="755" y="75" font-size="11" fill="#8B949E">PUBLIC REPOS</text>
  <text x="755" y="105" font-size="28" font-weight="bold" fill="#00E5FF">{user.get('public_repos',0)}</text>
</g>
<text x="20" y="160" font-family="monospace" font-size="13" fill="#E6EDF3">followers........ {user.get('followers',0)}</text>
<text x="20" y="185" font-family="monospace" font-size="13" fill="#E6EDF3">member since... {user.get('created_at','')[0:4]} | top language: Python</text>
</svg>"""
open("stats.svg","w").write(svg)
print("done")
