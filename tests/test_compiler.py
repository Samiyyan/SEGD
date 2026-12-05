from pathlib import Path

import pytest

from segd.compiler.compiler import compile_source, compile_file
from segd.compiler.errors import SEGDCompileError


def test_variables_and_game_config():
    js = compile_source('game width 640\ngame height 360\nset score to 10\n')
    assert 'runtime.configure({"title": "SEGD Game", "width": 640, "height": 360' in js
    assert 'runtime.set("score", 10)' in js


def test_object_and_movement():
    js = compile_source('make player hero at 10 20 size 30 40 color "#fff"\nmove hero right 5\n')
    assert 'runtime.make("hero"' in js
    assert 'runtime.move("hero", "right", 5)' in js


def test_event_condition_and_collision():
    js = compile_source('make player hero at 0 0\nmake item coin at 10 10\non update\n  if hero touches coin\n    add 5\non collision hero coin\n  delete coin\n')
    assert 'runtime.on("update"' in js
    assert 'runtime.touches("hero", "coin")' in js
    assert 'runtime.on("collision"' in js


def test_invalid_command_reports_line():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('make player hero\nthis is nonsense\n', 'bad.segd')
    assert error.value.line == 2
    assert 'bad.segd:2' in str(error.value)


def test_indentation_error():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('on start\nmove hero right 1\n')
    assert 'indented' in str(error.value)


def test_missing_object_is_semantic_error():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('move hero left 5\n', 'missing.segd')
    assert 'has not been created' in str(error.value)


def test_all_examples_compile(tmp_path):
    examples = Path(__file__).parents[1] / "examples"
    for file in sorted(examples.glob("*/main.segd")):
        js = compile_source(file.read_text(encoding="utf-8"), str(file))
        assert "runtime.configure" in js


def test_html_export(tmp_path):
    source = tmp_path / "main.segd"
    source.write_text('game title "Test"\nmake player hero at 0 0\n', encoding="utf-8")
    output = compile_file(source, tmp_path / "dist")
    assert (output / "index.html").is_file()
    assert (output / "runtime.js").is_file()
    assert (output / "game.js").is_file()
    html = (output / "index.html").read_text(encoding="utf-8")
    assert '<canvas id="game"' in html
