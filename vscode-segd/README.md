# SEGD for Visual Studio Code

This extension adds first-class `.segd` file support:

- real SEGD syntax highlighting;
- the SEGD file icon;
- keyword and event completion suggestions;
- hover examples for SEGD commands;
- snippets for games, movement, collisions, timers, and key input;
- comment and off-side block behavior.

## Install for development

Open this repository in VS Code, then choose:

1. Run > Run and Debug.
2. Create a VS Code extension host, or press `F5`.

Alternatively, install `vsce` and package the extension:

```bash
cd vscode-segd
npm install --global @vscode/vsce
vsce package
code --install-extension segd-language-0.2.0.vsix
```
