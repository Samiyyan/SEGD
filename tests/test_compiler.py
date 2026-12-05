from pathlib import Path

import pytest

from segd.compiler.compiler import compile_source, compile_file, compile_module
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


def test_legacy_game_variable_conditions_still_use_game_runtime():
    js = compile_source('''game width 640
set score to 0
on update
  if score > 10
    add 1
''')
    assert 'if (runtime.vars["score"] > 10)' in js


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
        if file.parts[-2] == "general":
            assert "runtime.configure" not in js
        else:
            assert "runtime.configure" in js


def test_html_export(tmp_path):
    source = tmp_path / "main.segd"
    source.write_text('game title "Test"\nmake player hero at 0 0\n', encoding="utf-8")
    output = compile_file(source, tmp_path / "dist")
    assert (output / "index.html").is_file()
    assert (output / "runtime.js").is_file()
    assert "window.runtime = runtime" in (output / "runtime.js").read_text(encoding="utf-8")
    assert (output / "game.js").is_file()
    html = (output / "index.html").read_text(encoding="utf-8")
    assert '<canvas id="game"' in html


def test_general_functions_types_classes_loops_and_exceptions():
    source = '''let count: number = 0
function increment(amount: number) -> number
  return count + amount
class Counter
  let value: number = 0
  function increase()
    set this.value = this.value + 1
for item in [1, 2, 3]
  set count = count + item
try
  throw "problem"
catch error
  print(error)
'''
    js = compile_source(source, "general.segd")
    assert "let count = 0;" in js
    assert "function increment(amount)" in js
    assert "class Counter" in js
    assert "for (const item of [1, 2, 3])" in js
    assert "catch (error)" in js
    assert "std.print(error)" in js
    assert "runtime.configure" not in js


def test_general_async_and_boolean_expressions():
    js = compile_source('''async function load()
  return await fetch("https://example.com")
let okay = true and 2 > 1
''', "async.segd")
    assert "async function load()" in js
    assert "await fetch(" in js
    assert "true &&" in js
    assert "const std = Object.freeze" in js


def test_type_annotation_mismatch_reports_source_location():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('let score: number = "many"\n', "types.segd")
    assert "types.segd:1" in str(error.value)
    assert "Expected a number" in str(error.value)


def test_constants_cannot_be_reassigned():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('const limit = 10\nset limit = 11\n', "constant.segd")
    assert "Cannot change" in str(error.value)


def test_unknown_type_annotation_is_rejected():
    with pytest.raises(SEGDCompileError) as error:
        compile_source("let user: mystery = 1\n", "unknown-type.segd")
    assert 'Unknown type "mystery"' in str(error.value)


def test_return_and_await_context_errors():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('return 5\n', "return.segd")
    assert "inside a function" in str(error.value)

    with pytest.raises(SEGDCompileError) as error:
        compile_source('function wrong()\n  return await fetch("url")\n', "await.segd")
    assert "inside an async function" in str(error.value)


def test_game_module_and_top_level_await_limits_are_reported():
    with pytest.raises(SEGDCompileError) as error:
        compile_source('''game width 640
let ready = await std.wait(10)
''', "game-await.segd")
    assert "Top-level await is not supported" in str(error.value)

    with pytest.raises(SEGDCompileError) as error:
        compile_source('''game width 640
from "./helpers.segd" import greet
''', "game-import.segd")
    assert "cannot import modules yet" in str(error.value)


def test_compile_imported_modules(tmp_path):
    (tmp_path / "math.segd").write_text(
        "export function add(a: number, b: number) -> number\n  return a + b\n",
        encoding="utf-8",
    )
    entry = tmp_path / "main.segd"
    entry.write_text(
        'from "./math.segd" import add\nprint(add(2, 3))\n',
        encoding="utf-8",
    )
    output = compile_module(entry, tmp_path / "out" / "main.mjs")
    main_js = output.read_text(encoding="utf-8")
    assert 'from "./math.mjs"' in main_js
    assert "export function add(a, b)" in (output.parent / "math.mjs").read_text(encoding="utf-8")
