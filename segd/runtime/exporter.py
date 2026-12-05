from pathlib import Path
import shutil


RUNTIME_FILES = Path(__file__).parent / "runtime.js"


def export_project(output_dir: Path, program_js: str, source_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(RUNTIME_FILES, output_dir / "runtime.js")

    assets_dir = output_dir / "assets"
    assets_dir.mkdir(exist_ok=True)
    for name in ("assets", "images", "sounds", "music"):
        source = source_dir / name
        if source.is_dir():
            for item in source.iterdir():
                if item.is_file():
                    shutil.copy2(item, assets_dir / item.name)

    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>SEGD Game</title>
  <style>
    html, body {{ margin: 0; background: #111; overflow: hidden; }}
    canvas {{ display: block; margin: auto; max-width: 100vw; max-height: 100vh; }}
  </style>
</head>
<body>
  <canvas id="game" width="960" height="540" aria-label="SEGD game"></canvas>
  <script src="runtime.js"></script>
  <script>
{program_js}

runtime.fire("start");
  </script>
</body>
</html>
"""
    (output_dir / "index.html").write_text(html, encoding="utf-8")
    (output_dir / "game.js").write_text(program_js, encoding="utf-8")
    return output_dir
