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

LANGUAGE_FEATURES = [
    ("variables", "let score: number = 0", "Create a variable that can be reassigned."),
    ("constants", 'const name: text = "Ari"', "Create a binding that cannot be reassigned."),
    ("types", "let active: boolean = true", "Use number, text, boolean, and list annotations."),
    ("expressions", "let total = (price * count) + tax", "Combine values with arithmetic, comparison, and logical operators."),
    ("functions", "function add(a: number, b: number) -> number", "Declare a reusable function with optional type annotations."),
    ("return", "return result", "Return a value from a function."),
    ("classes", "class Counter", "Create classes with fields and methods."),
    ("conditions", "if score >= 10", "Choose a block according to a condition."),
    ("for-loops", "for item in items", "Repeat once for every value in a list."),
    ("while-loops", "while score < 100", "Repeat while a condition remains true."),
    ("modules", 'from "./math.segd" import add', "Import named exports from a relative SEGD module."),
    ("exports", "export function add(a, b)", "Make a function or class available to another module."),
    ("exceptions", "try", "Run code with a catch block for errors."),
    ("throw", 'throw "Something went wrong"', "Raise an exception."),
    ("async", "async function load_data()", "Declare an asynchronous function."),
    ("await", "let response = await fetch(url)", "Wait for an asynchronous result."),
    ("print", 'print("Hello, world")', "Write a value to the terminal."),
    ("standard-library", "std.clamp(value, min, max)", "Use built-in printing, conversion, math, list-length, random, and async delay helpers."),
]

CSS = '''*{box-sizing:border-box}body{margin:0;font-family:system-ui,-apple-system,Segoe UI,sans-serif;color:#e8edf4;background:#0b1020}a{color:#62d6a2}.top{height:64px;display:flex;align-items:center;gap:16px;padding:0 24px;border-bottom:1px solid #26304a;background:#11182a}.top img{height:38px}.top strong{letter-spacing:.08em}.layout{display:grid;grid-template-columns:260px 1fr;min-height:calc(100vh - 64px)}aside{padding:20px;border-right:1px solid #26304a}aside a{display:block;padding:6px 8px;text-decoration:none;color:#cbd5e1}aside a:hover{background:#19223a;border-radius:6px}main{max-width:850px;padding:36px}.card{background:#11182a;border:1px solid #26304a;border-radius:10px;padding:18px;margin:18px 0}.badge{display:inline-block;padding:4px 8px;border-radius:999px;background:#173d31;color:#62d6a2;font-size:12px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.grid a{display:block;padding:14px;background:#11182a;border:1px solid #26304a;border-radius:8px;text-decoration:none;color:#e8edf4}pre{overflow:auto;padding:16px;background:#070a12;border-radius:8px;border:1px solid #26304a;color:#a9d6ff}.nav{display:flex;justify-content:space-between;margin-top:30px}input{width:100%;padding:10px;border:1px solid #26304a;border-radius:6px;background:#080d1b;color:white}footer{grid-column:2;max-width:850px;padding:0 36px 24px;color:#98a4b7;font-size:13px}@media(max-width:720px){.layout{grid-template-columns:1fr}aside{border-right:0;border-bottom:1px solid #26304a}main{padding:24px 18px}footer{grid-column:1;padding:0 18px 24px}}'''

def header(title: str):
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} - SEGD</title><style>{CSS}</style></head><body><div class="top"><img src="../logo.png" alt="SEGD"><strong>SEGD DOCUMENTATION</strong></div><div class="layout"><aside><input id="search" placeholder="Search documentation"><nav id="nav">'''

def footer():
    return '''</nav></aside><script src="../search.js"></script><footer><p>Copyright (c) 2026 Samiyyan Alam Mridha. SEGD source and documentation are distributed under the MIT License.</p></footer></div></body></html>'''

NAV = '<a href="../index.html">Home</a><a href="../getting-started.html">Getting started</a><a href="../language/index.html">General language</a><a href="../variables/set.html">Variables</a><a href="../objects/make.html">Objects</a><a href="../commands/move.html">Commands</a><a href="../events/on-start.html">Events</a><a href="../conditions/touches.html">Conditions</a><a href="../operators/comparison.html">Operators</a><a href="../syntax/game.html">Game syntax</a><a href="../input/keyboard.html">Input</a><a href="../graphics/background.html">Graphics</a><a href="../audio/play-sound.html">Audio</a>'
ROOT_NAV = NAV.replace('href="../', 'href="')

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
<h2>Implementation status</h2><p><strong>Implemented</strong> in the current SEGD compiler and runtime.</p>
<div class="nav"><a href="../index.html">Previous: documentation home</a><a href="../index.html">Next: documentation home</a></div></main>{footer()}'''
    out = DOCS / category / f"{slug}.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def main():
    import html
    (DOCS / "tutorials").mkdir(parents=True, exist_ok=True)
    for category, slug, kind, syntax, explanation, related in FEATURES:
        page(category, slug, slug.replace("-", " ").title(), kind, syntax, explanation, related)

    index = header("SEGD Home").replace('../logo.png','logo.png')
    index = index.replace('<script src="../search.js"></script>', '<script src="search.js"></script>')
    index += ROOT_NAV + "</nav></aside><main><img src=\"logo.png\" alt=\"SEGD logo\" width=\"180\"><h1>Software Engine for General Development</h1><p>One Language. Everything.</p><p>SEGD is a beginner-friendly language compiled to JavaScript modules, with existing support for Canvas-based HTML5 games. Other frameworks and targets are future work.</p><div class=\"grid\"><a href=\"getting-started.html\"><strong>Getting started</strong><br>Install SEGD and run a program</a><a href=\"LANGUAGE.html\"><strong>Language reference</strong><br>Functions, classes, modules, errors, async</a><a href=\"examples/index.html\"><strong>Examples</strong><br>General-purpose and game samples</a></div><p>Copyright (c) 2026 Samiyyan Alam Mridha. MIT License.</p></main>" + footer().replace('../search.js','search.js')
    (DOCS / "index.html").write_text(index, encoding="utf-8")

    getting = header("Getting started").replace('../logo.png', 'logo.png')
    getting += ROOT_NAV + "</nav></aside><main><h1>Getting started</h1><div class=\"card\"><h2>1. Install from source</h2><pre><code>python -m pip install -e .</code></pre><p>When a PyPI release is available, install with <code>python -m pip install segd-lang</code>.</p></div><div class=\"card\"><h2>2. Create and run a general project</h2><pre><code>segd new hello\n# Save a program in hello/main.segd\nsegd run hello/main.segd</code></pre><p>General programs require Node.js 18 or later.</p></div><div class=\"card\"><h2>3. Write main.segd</h2><pre><code>function greet(name: text) -> text\n  return \"Hello, \" + name\n\nprint(greet(\"world\"))</code></pre></div><div class=\"card\"><h2>4. Compile modules</h2><pre><code>segd compile hello/main.segd -o build/main.mjs</code></pre></div><div class=\"card\"><h2>HTML5 game workflow</h2><pre><code>segd new my-game --template game\nsegd run my-game/main.segd\nsegd build my-game/main.segd -o build/my-game</code></pre></div><p>Web frameworks, databases, and native application targets are not yet included.</p></main>" + footer().replace('../search.js','search.js')
    (DOCS / "getting-started.html").write_text(getting, encoding="utf-8")

    (DOCS / "LANGUAGE.html").write_text(header("Language").replace('../logo.png','logo.png') + ROOT_NAV + "</nav></aside><main><h1>Language overview</h1><p>SEGD means Software Engine for General Development. The slogan is One Language. Everything.</p><p>The current compiler emits JavaScript ES modules. Supported general syntax includes typed variable annotations, expressions, functions, classes, imports and exports, conditions, loops, exceptions, and async/await. The existing game syntax and Canvas HTML5 export remain available.</p><pre><code>function greet(name: text) -> text\n  return \"Hello, \" + name\n\nprint(greet(\"world\"))</code></pre><p>Read the <a href=\"language/index.html\">general language pages</a>. Other platforms and frameworks are future work.</p></main>" + footer().replace('../search.js','search.js'), encoding="utf-8")

    language_dir = DOCS / "language"
    language_dir.mkdir(exist_ok=True)
    language_nav = NAV
    language_index = header("General SEGD language").replace('../logo.png', '../logo.png')
    feature_cards = []
    for slug, syntax, explanation in LANGUAGE_FEATURES:
        feature_cards.append(f'<a href="{slug}.html"><strong>{slug.replace("-", " ").title()}</strong><br>{explanation}</a>')
        content = header(slug.replace("-", " ").title()) + language_nav + "</nav></aside><main>"
        content += f'<span class="badge">Implemented foundation</span><h1>{slug.replace("-", " ").title()}</h1><p>{explanation}</p>'
        content += f'<h2>Syntax</h2><pre><code>{syntax}</code></pre>'
        content += f'<h2>Practical example</h2><pre><code>function greet(name: text) -> text\\n  return "Hello, " + name\\n\\nprint(greet("world"))</code></pre>'
        content += '<h2>Status and limitations</h2><p>This feature compiles to JavaScript modules. See <a href="../LANGUAGE.html">the full language specification</a> for current limitations and supported syntax.</p></main>' + footer()
        (language_dir / f"{slug}.html").write_text(content, encoding="utf-8")
    language_index += NAV + "</nav></aside><main><h1>General-purpose language</h1><p>SEGD now provides a general-purpose compiler foundation alongside the existing game syntax.</p><p>It compiles supported features to JavaScript ES modules. Web frameworks, server frameworks, databases, and native application targets remain future work.</p><div class=\"grid\">" + "".join(feature_cards) + '</div><p><a href="../LANGUAGE.html">Full language specification</a></p></main>' + footer()
    (language_dir / "index.html").write_text(language_index, encoding="utf-8")

    example_dir = DOCS / "examples"; example_dir.mkdir(exist_ok=True)
    sample_files = [
        ("snake", ROOT / "examples/snake/main.segd", "Snake game sample"),
        ("platformer", ROOT / "examples/platformer/main.segd", "Platform game sample"),
        ("shooter", ROOT / "examples/shooter/main.segd", "Shooting game sample"),
        ("collecting", ROOT / "examples/collecting/main.segd", "Collecting game sample"),
        ("pong", ROOT / "examples/pong/main.segd", "Pong-style sample"),
        ("general", ROOT / "examples/general/main.segd", "General-purpose language sample"),
        ("async", ROOT / "examples/general/async.segd", "Async and await sample"),
    ]
    links = "".join(f'<a href="{name}.html"><strong>{name.title()}</strong><br>{description}</a>' for name, _, description in sample_files)
    (example_dir / "index.html").write_text(header("Examples").replace('../logo.png','../logo.png') + NAV + f"</nav></aside><main><h1>SEGD examples</h1><p>Game samples and general-purpose programs supported by the current compiler.</p><div class=\"grid\">{links}</div></main>" + footer(), encoding="utf-8")
    for name, source_file, description in sample_files:
        code = html.escape(source_file.read_text(encoding="utf-8"))
        source_path = source_file.relative_to(ROOT).as_posix()
        detail = header(name.title()).replace('../logo.png','../logo.png') + NAV
        detail += f"</nav></aside><main><h1>{name.title()}</h1><p>{description}</p><pre><code>{code}</code></pre><h2>Try it</h2><pre><code>segd check {html.escape(source_path)}</code></pre><p>General programs run with Node.js. Game projects run in a browser and can be exported as HTML5.</p><div class=\"nav\"><a href=\"index.html\">Back to examples</a><a href=\"../getting-started.html\">Getting started</a></div></main>" + footer()
        (example_dir / f"{name}.html").write_text(detail, encoding="utf-8")

    search_items = [{"title": title, "slug": slug, "category": category} for category, slug, title, *_ in FEATURES]
    search_items += [{"title": slug.replace("-", " ").title(), "slug": slug, "category": "language"} for slug, *_ in LANGUAGE_FEATURES]
    import json
    (DOCS / "search.json").write_text(json.dumps(search_items), encoding="utf-8")
    (DOCS / "search.js").write_text("""const input=document.getElementById('search');if(input){input.addEventListener('input',()=>{const q=input.value.toLowerCase();const nested=location.pathname.includes('/objects/')||location.pathname.includes('/commands/')||location.pathname.includes('/events/')||location.pathname.includes('/syntax/')||location.pathname.includes('/variables/')||location.pathname.includes('/properties/')||location.pathname.includes('/audio/')||location.pathname.includes('/input/')||location.pathname.includes('/conditions/')||location.pathname.includes('/operators/')||location.pathname.includes('/graphics/')||location.pathname.includes('/language/');fetch(nested?'../search.json':'search.json').then(r=>r.json()).then(items=>{const nav=document.getElementById('nav');const matches=items.filter(x=>x.title.toLowerCase().includes(q)||x.category.includes(q)).slice(0,20);nav.innerHTML='<a href=\"../index.html\">Home</a>'+matches.map(x=>`<a href=\"${nested?'../':''}${x.category}/${x.slug}.html\">${x.title}</a>`).join('')});});}""", encoding="utf-8")


if __name__ == "__main__":
    main()
