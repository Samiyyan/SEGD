from segd.cli import main


def test_check_valid_file(tmp_path):
    file = tmp_path / "game.segd"
    file.write_text('make player hero at 10 10\n', encoding="utf-8")
    assert main(["check", str(file)]) == 0


def test_check_missing_file(tmp_path, capsys):
    assert main(["check", str(tmp_path / "missing.segd")]) == 1


def test_new_project(tmp_path):
    project = tmp_path / "new-game"
    assert main(["new", str(project)]) == 0
    assert (project / "main.segd").is_file()
    assert (project / "assets").is_dir()
    assert "function greet" in (project / "main.segd").read_text(encoding="utf-8")


def test_build_command(tmp_path):
    file = tmp_path / "game.segd"
    file.write_text('game title "CLI Build"\nmake item coin at 20 20\n', encoding="utf-8")
    output = tmp_path / "dist"
    assert main(["build", str(file), "-o", str(output)]) == 0
    assert (output / "index.html").is_file()


def test_compile_command_for_general_program(tmp_path):
    file = tmp_path / "main.segd"
    file.write_text('function answer()\n  return 42\nprint(answer())\n', encoding="utf-8")
    output = tmp_path / "output.mjs"
    assert main(["compile", str(file), "-o", str(output)]) == 0
    assert "function answer()" in output.read_text(encoding="utf-8")
