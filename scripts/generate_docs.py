from pathlib import Path

ROOT = Path(__file__).parents[1]
DOCS = ROOT / "docs"

FEATURES = [
    ("variables", "set", "Variable", "set score to 0", "Store numbers, text, or booleans.", ["score"]),
    ("variables", "add", "Command", "add 10", "Increase the score.", ["subtract"]),
    ("variables", "subtract", "Command", "subtract 2", "Decrease the score.", ["add"]),
    ("objects", "make", "Command", 'make player hero at 100 100 size 40 40', "Create a player, enemy, item, or object.", ["delete", "show"]),
    ("objects", "delete", "Command", "delete coin", "Remove an object from the game.", ["make"]),
    ("objects", "show", "Command", "show hero", "Make an object visible.", ["hide"]),
    ("objects", "hide", "Command", "hide hero", "Make an object invisible.", ["show"]),
    ("objects", "player", "Object type", "make player hero", "A player-controlled or player-labeled object.", ["enemy", "item"]),
    ("objects", "enemy", "Object type", "make enemy monster", "An enemy or opponent object.", ["player", "item"]),
    ("objects", "item", "Object type", "make item coin", "A collectible or usable item.", ["enemy"]),
    ("commands", "move", "Command", "move hero left 5", "Move an object in a direction.", ["jump"]),
    ("commands", "jump", "Command", "jump hero force 500", "Give an object upward velocity.", ["move"]),
    ("commands", "display", "Command", 'display "Hello!" at 20 40', "Draw text on the screen.", ["say"]),
    ("commands", "say", "Command", 'say "Ready" at 20 40', "A friendly alias for display.", ["display"]),
    ("commands", "pause", "Command", "pause", "Pause the game loop.", ["resume"]),
    ("commands", "resume", "Command", "resume", "Resume a paused game.", ["pause"]),
    ("commands", "restart", "Command", "restart", "Reload the game.", ["end"]),
    ("commands", "end-game", "Command", "end game", "Stop the game loop.", ["restart"]),
    ("audio", "play-sound", "Audio command", 'play sound "jump.wav"', "Play a short sound effect.", ["play-music"]),
    ("audio", "play-music", "Audio command", 'play music "music.wav"', "Play and loop background music.", ["stop-music"]),
    ("audio", "stop-music", "Audio command", "stop music", "Stop the background music.", ["play-music"]),
    ("audio", "volume", "Audio command", "volume 0.5", "Set audio volume from 0 to 1.", ["play-sound"]),
    ("events", "on-start", "Event", "on start", "Run commands when the game begins.", ["on-update"]),
    ("events", "on-update", "Event", "on update", "Run commands every frame.", ["on-key"]),
    ("events", "on-key", "Event", "on key space", "Run commands for a key action.", ["on-mouse"]),
    ("events", "on-mouse", "Event", "on mouse down", "Respond to a mouse button.", ["on-update"]),
    ("events", "on-collision", "Event", "on collision hero coin", "Run commands when two objects touch.", ["touches"]),
    ("events", "every", "Event", "every 1 seconds", "Run commands on a timer.", ["wait"]),
    ("syntax", "game", "Syntax feature", 'game title "My Game"', "Configure title, size, FPS, and background.", ["set"]),
    ("syntax", "set", "Syntax feature", "set speed to 5", "Set a variable or object property.", ["make"]),
    ("syntax", "if", "Syntax feature", "if score > 10", "Run a block only when a condition is true.", ["while"]),
    ("syntax", "repeat", "Syntax feature", "repeat 10 times", "Repeat a block a fixed number of times.", ["forever"]),
    ("syntax", "while", "Syntax feature", "while score < 100", "Repeat while a condition is true.", ["if"]),
    ("syntax", "forever", "Syntax feature", "forever", "Repeat a block during the game.", ["repeat"]),
    ("input", "keyboard", "Input feature", "if key left is down", "Read arrow and letter keys.", ["mouse"]),
    ("input", "mouse", "Input feature", "if mouse is down", "Read the mouse button.", ["keyboard"]),
    ("conditions", "touches", "Condition", "if hero touches coin", "Check whether two objects overlap.", ["on-collision"]),
    ("conditions", "key-down", "Condition", "if key left is down", "Check whether a key is held.", ["keyboard"]),
    ("operators", "comparison", "Operator", "if score >= 10", "Compare values with >, <, >=, <=, =, or ==.", ["is"]),
    ("operators", "is", "Operator", "if score is equal to 10", "Compare values in friendly English.", ["comparison"]),
    ("properties", "x", "Property", "set hero x to 100", "Set an object's horizontal position.", ["y"]),
    ("properties", "y", "Property", "set hero y to 100", "Set an object's vertical position.", ["x"]),
    ("properties", "size", "Property", "make player hero size 40 40", "Set an object's width and height.", ["image"]),
    ("properties", "image", "Property", 'make enemy bot image "bot.png"', "Display an image for an object.", ["color"]),
    ("properties", "color", "Property", 'make player hero color "#58a6ff"', "Set an object's fallback Canvas color.", ["image"]),
    ("properties", "speed", "Property", "set hero speed to 220", "Set an object movement speed.", ["gravity"]),
    ("properties", "gravity", "Property", "set hero gravity to 900", "Apply downward acceleration.", ["jump"]),
    ("graphics", "background", "Graphics setting", 'game background "#1b1f2a"', "Set the Canvas background color.", ["display"]),
]

CSS = '''*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,sans-serif;color:#e8edf4;background:#0b1020}a{color:#62d6a2}.top{height:64px;display:flex;align-items:center;gap:16px;padding:0 24px;border-bottom:1px solid #26304a;background:#11182a}.top img{height:38px}.top strong{letter-spacing:.08em}.layout{display:grid;grid-template-columns:260px 1fr;min-height:calc(100vh - 64px)}aside{padding:20px;border-right:1px solid #26304a}aside a{display:block;padding:6px 8px;text-decoration:none;color:#cbd5e1}aside a:hover{background:#19223a;border-radius:6px}main{max-width:850px;padding:36px}.card{background:#11182a;border:1px solid #26304a;border-radius:10px;padding:18px;margin:18px 0}.badge{display:inline-block;padding:4px 8px;border-radius:999px;background:#173d31;color:#62d6a2;font-size:12px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.grid a{display:block;padding:14px;background:#11182a;border:1px solid #26304a;border-radius:8px;text-decoration:none;color:#e8edf4}pre{overflow:auto;padding:16px;background:#070a12;border-radius:8px;border:1px solid #26304a;color:#a9d6ff}.nav{display:flex;justify-content:space-between;margin-top:30px}input{width:100%;padding:10px;border:1px solid #26304a;border-radius:6px;background:#080d1b;color:white}footer{grid-column:2;max-width:850px;padding:0 36px 24px;color:#98a4b7;font-size:13px}@media(max-width:720px){.layout{grid-template-columns:1fr}aside{border-right:0;border-bottom:1px solid #26304a}main{padding:24px 18px}footer{grid-column:1;padding:0 18px 24px}}'''

def header(title: str):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} - SEGD</title><style>{CSS}</style></head><body><div class="top"><img src="../logo.png" alt="SEGD"><strong>SEGD DOCUMENTATION</strong></div><div class="layout"><aside><input id="search" placeholder="Search documentation"><nav id="nav">'''

def footer():
    return '''</nav></aside><script src="../search.js"></script><footer><p>Copyright (c) 2026 Samiyyan Alam Mridha. SEGD source and documentation are distributed under the MIT License.</p></footer></div></body></html>'''

NAV = '<a href="../index.html">Home</a><a href="../getting-started.html">Getting started</a><a href="../variables/set.html">Variables</a><a href="../objects/make.html">Objects</a><a href="../commands/move.html">Commands</a><a href="../events/on-start.html">Events</a><a href="../conditions/touches.html">Conditions</a><a href="../operators/comparison.html">Operators</a><a href="../syntax/game.html">Syntax</a><a href="../input/keyboard.html">Input</a><a href="../graphics/background.html">Graphics</a><a href="../audio/play-sound.html">Audio</a>'

def page(category, slug, title, kind, syntax, explanation, related):
    related_links = "".join(f'<a href="../{category}/{s}.html">{s}</a>' for s in related if (DOCS / category / f"{s}.html").exists())
    # Cross-category links are handled as text in the first release.
    mistakes = "Common mistake: write the command exactly as shown, and indent commands inside a block."
    example = f'''game title "Feature Example"\\n{syntax}\\n'''
    nav_after = "</nav></aside><main>"
    html = header(title) + NAV + nav_after
    html += f'''<span class="badge">Implemented</span><h1>{title}</h1><p>{explanation}</p>
<h2>Syntax</h2><pre><code>{syntax}</code></pre>
<h2>Type</h2><p>{kind}</p>
<h2>Beginner example</h2><pre><code>{example}</code></pre>
<h2>Practical game example</h2><pre><code>{syntax}</code></pre>
<h2>Common mistakes</h2><p>{mistakes}</p>
<h2>Related commands</h2><p>{related_links or "See the documentation categories."}</p>
<h2>Implementation status</h2><p><strong>Implemented</strong> in the SEGD 0.1.0 compiler and runtime.</p>
<div class="nav"><a href="../index.html">Previous: documentation home</a><a href="../index.html">Next: documentation home</a></div></main>{footer()}'''
    out = DOCS / category / f"{slug}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def main():
    (DOCS / "tutorials").mkdir(parents=True, exist_ok=True)
    for category, slug, kind, syntax, explanation, related in FEATURES:
        page(category, slug, slug.replace("-", " ").title(), kind, syntax, explanation, related)

    index = header("SEGD Home").replace('../logo.png','logo.png')
    index = index.replace('<script src="../search.js"></script>', '<script src="search.js"></script>')
    index += NAV + "</nav></aside><main><img src=\"logo.png\" alt=\"SEGD logo\" width=\"180\"><h1>Super Easy Game Development</h1><p>Write less. Understand faster. Build games.</p><div class=\"grid\"><a href=\"getting-started.html\"><strong>Getting started</strong><br>Build your first game</a><a href=\"LANGUAGE.html\"><strong>Language reference</strong><br>Read the complete syntax</a><a href=\"examples/index.html\"><strong>Examples</strong><br>Try five games</a></div></main>" + footer().replace('../search.js','search.js')
    (DOCS / "index.html").write_text(index, encoding="utf-8")

    getting = header("Getting started")
    getting += NAV + "</nav></aside><main><h1>Getting started</h1><div class=\"card\"><h2>1. Install</h2><pre><code>python -m pip install -e .</code></pre></div><div class=\"card\"><h2>2. Create</h2><pre><code>segd new my-game</code></pre></div><div class=\"card\"><h2>3. Run</h2><pre><code>segd run my-game/main.segd</code></pre></div><div class=\"card\"><h2>4. Build</h2><pre><code>segd build my-game/main.segd -o build/my-game</code></pre></div></main>" + footer()
    (DOCS / "getting-started.html").write_text(getting, encoding="utf-8")

    (DOCS / "LANGUAGE.html").write_text(header("Language").replace('../logo.png','logo.png') + NAV + "</nav></aside><main><h1>Language overview</h1><p>SEGD uses short one-line commands and indented blocks.</p><pre><code>make player hero at 100 100\non update\n  if key left is down\n    move hero left 5</code></pre></main>" + footer(), encoding="utf-8")

    example_dir = DOCS / "examples"; example_dir.mkdir(exist_ok=True)
    links = "".join(f'<a href="../../examples/{name}/main.segd">{name.title()}</a>' for name in ("snake","platformer","shooter","collecting","pong"))
    (example_dir / "index.html").write_text(header("Examples").replace('../logo.png','../logo.png') + NAV + f"</nav></aside><main><h1>Example games</h1><div class=\"grid\">{links}</div></main>" + footer(), encoding="utf-8")

    search_items = [{"title": title, "slug": slug, "category": category} for category, slug, title, *_ in FEATURES]
    import json
    (DOCS / "search.json").write_text(json.dumps(search_items), encoding="utf-8")
    (DOCS / "search.js").write_text("""const input=document.getElementById('search');if(input){input.addEventListener('input',()=>{const q=input.value.toLowerCase();const nested=location.pathname.includes('/objects/')||location.pathname.includes('/commands/')||location.pathname.includes('/events/')||location.pathname.includes('/syntax/')||location.pathname.includes('/variables/')||location.pathname.includes('/properties/')||location.pathname.includes('/audio/')||location.pathname.includes('/input/')||location.pathname.includes('/conditions/')||location.pathname.includes('/operators/')||location.pathname.includes('/graphics/');fetch(nested?'../search.json':'search.json').then(r=>r.json()).then(items=>{const nav=document.getElementById('nav');const matches=items.filter(x=>x.title.toLowerCase().includes(q)||x.category.includes(q)).slice(0,20);nav.innerHTML='<a href=\"../index.html\">Home</a>'+matches.map(x=>`<a href=\"${nested?'../':''}${x.category}/${x.slug}.html\">${x.title}</a>`).join('')});});}""", encoding="utf-8")


if __name__ == "__main__":
    main()
