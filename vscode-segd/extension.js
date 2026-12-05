const vscode = require("vscode");

const commands = [
  ["game", "Set a game configuration value.", 'game title "My Game"'],
  ["set", "Set a variable or object property.", "set score to 0"],
  ["make", "Create a game object.", 'make player hero at 100 100 size 40 40'],
  ["move", "Move an object.", "move hero right 5"],
  ["jump", "Jump or apply upward velocity.", "jump hero force 500"],
  ["delete", "Remove an object.", "delete coin"],
  ["show", "Make an object visible.", "show hero"],
  ["hide", "Make an object invisible.", "hide hero"],
  ["display", "Draw text.", 'display "Hello!" at 20 40'],
  ["say", "Draw text using a shorter command.", 'say "Ready" at 20 40'],
  ["play", "Play sound or music.", 'play sound "jump.wav"'],
  ["stop", "Stop music.", "stop music"],
  ["volume", "Set audio volume from 0 to 1.", "volume 0.5"],
  ["on", "Create an event block.", "on start"],
  ["if", "Run a block when a condition is true.", "if key right is down"],
  ["repeat", "Repeat a block.", "repeat 10 times"],
  ["while", "Repeat while a condition is true.", "while score < 100"],
  ["forever", "Repeat a block every frame.", "forever"],
  ["every", "Repeat a block on a timer.", "every 1 seconds"],
  ["pause", "Pause the game.", "pause"],
  ["resume", "Resume the game.", "resume"],
  ["restart", "Restart the game.", "restart"],
  ["add", "Increase score.", "add 10"],
  ["subtract", "Decrease score.", "subtract 2"],
  ["function", "Declare a function.", "function greet(name: text) -> text"],
  ["class", "Declare a class.", "class Player"],
  ["let", "Declare a mutable variable.", "let score: number = 0"],
  ["const", "Declare a constant.", 'const title: text = "Hello"'],
  ["for", "Loop through a list.", "for item in items"],
  ["try", "Handle an error with catch.", "try"],
  ["async", "Declare asynchronous work.", "async function load_data()"],
  ["await", "Wait for an async result.", "await fetch(url)"],
  ["import", "Import names from another SEGD module.", 'from "./math.segd" import add'],
  ["print", "Write a value to the terminal.", 'print("Hello")']
];

const eventDetails = [
  ["start", "Runs once when the game starts."],
  ["update", "Runs every frame."],
  ["key", "Checks or responds to a keyboard key."],
  ["mouse", "Checks or responds to a mouse button."],
  ["collision", "Runs when two objects touch."]
];

function activate(context) {
  const completionProvider = vscode.languages.registerCompletionItemProvider("segd", {
    provideCompletionItems(document, position) {
      const items = commands.map(([label, detail, insertText]) => {
        const item = new vscode.CompletionItem(label, vscode.CompletionItemKind.Keyword);
        item.detail = detail;
        item.insertText = insertText;
        item.documentation = new vscode.MarkdownString(`\`\`\`segd\n${insertText}\n\`\`\``);
        return item;
      });
      for (const [label, detail] of eventDetails) {
        const item = new vscode.CompletionItem(label, vscode.CompletionItemKind.Event);
        item.detail = detail;
        items.push(item);
      }
      return items;
    }
  });

  const hoverProvider = vscode.languages.registerHoverProvider("segd", {
    provideHover(document, position) {
      const range = document.getWordRangeAtPosition(position);
      if (!range) return;
      const word = document.getText(range).toLower();
      const command = commands.find(([label]) => label === word);
      if (!command) return;
      const [, detail, example] = command;
      return new vscode.Hover(
        new vscode.MarkdownString(`**${word}** — ${detail}\n\n\`\`\`segd\n${example}\n\`\`\``)
      );
    }
  });

  context.subscriptions.push(completionProvider, hoverProvider);
}

function deactivate() {}

module.exports = { activate, deactivate };
