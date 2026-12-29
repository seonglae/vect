# Vect

<img src="https://raw.githubusercontent.com/seonglae/vect/main/.github/icon.png" width="80" alt="Vect" />

**AI-native IDE.** One window over Claude Code, Codex, OpenCode and Hermes, for writing, research and code alike.

[vectai.org](https://vectai.org) · [Documentation](https://vectai.org/docs) · [Changelog](./CHANGELOG.md) · [Support](https://vectai.org/support)

<img src="https://raw.githubusercontent.com/seonglae/vect/main/docs/vect-app.webp" width="910" alt="The Vect desktop app" />

## Install

**macOS and Linux**

```bash
curl -fsSL https://raw.githubusercontent.com/seonglae/vect/main/scripts/install.sh | bash
```

**Windows**

```powershell
irm https://raw.githubusercontent.com/seonglae/vect/main/scripts/install.ps1 | iex
```

Or take the installer for your system from [releases](https://github.com/seonglae/vect/releases/latest).

Vect runs on Macs with Apple silicon on macOS 13.4 or later, on 64-bit Windows 10 and 11, and on 64-bit Linux from Ubuntu 24.04, Debian 13 or Fedora 40 on. Versions 0.3.7 to 0.3.20 are narrower than that: on Linux they need Ubuntu 26.04 or glibc 2.43, and on Windows they may ask for [Microsoft's Visual C++ Redistributable](https://aka.ms/vs/17/release/vc_redist.x64.exe).

The Mac app is signed and notarized. The Mac app, the Windows installer and the Linux AppImage keep themselves up to date from this page. The .deb is updated by installing the newer one.

## What you get

- **One window for the whole project.** A tab holds the conversation, a terminal and a browser pane, with your files a click away in the side panel. Drag any pane onto the edge of another and it splits there. It opens as just the conversation, and the rest appears when you ask for it.
- **A room, not one agent.** Put several agents on the same work. They divide it up, read what the others have written, and the room says so when two of them touch the same file at once.
- **Every conversation in one place.** What you and Claude Code or Codex said on this computer can be browsed, searched and resumed here, including what you started in a terminal before you had Vect.
- **Agents can drive the app.** `vect mcp serve` hands any agent Vect itself as tools: running things in the terminal you are looking at, opening a page in the browser pane, starting other agents, and reading and writing what the project remembers. What they do lands in the audit trail.
- **In your terminal too.** `vect chat` opens the same agent wherever you already are, with the same project memory and the same permission prompts, and `vect room` puts several on one task from a script.
- **Say it instead of typing it.** Dictation and reading aloud run on your computer, so your voice goes nowhere else.

## What leaves your computer

You need no Vect account and no Vect server to work. Each agent talks to its own model provider, exactly as it does in a terminal, and your project files stay where they are.

Once a day Vect sends anonymous usage totals: which features were used and how often, without files, prompts or an ID. Turn them off in Settings → About.

To reach your rooms from a phone or another assistant you sign in, and Vect's relay carries the messages. [What it keeps and how to delete it](https://vectai.org/privacy).

## Documentation

| | |
|---|---|
| [Getting started](https://vectai.org/docs/getting-started) | Install it, point it at a project, start the first session. |
| [Sessions](https://vectai.org/docs/sessions) | Browsing, resuming and searching every conversation on the machine. |
| [Workspaces](https://vectai.org/docs/workspaces) | One tab per project, panes docked where you want them. |
| [Rooms](https://vectai.org/docs/rooms) | Invite agents to a conversation and choose who should answer. |
| [Tasks](https://vectai.org/docs/tasks) | A room's todos: what each agent is asked to do, and what it handed in. |
| [Phone](https://vectai.org/docs/mobile) | Your rooms, questions and todos on an iPhone. |
| [Workflows](https://vectai.org/docs/workflows) | Steps for several agents in one file, drawn as a graph and run in order, from version 0.3.21. |
| [Vect MCP server](https://vectai.org/docs/vect-mcp) | Letting an agent use Vect itself as a tool. |
| [Settings](https://vectai.org/docs/settings) | Themes, density, keybindings and where they are stored. |
| [Agent providers](https://vectai.org/docs/agent-providers) | What each supported agent can and cannot do inside Vect. |
| [CLI](https://vectai.org/docs/cli) | Every `vect` subcommand. |
| [Keybindings](https://vectai.org/docs/keybindings) | Default bindings and how to rebind them. |

[examples/](./examples) has two files to start from: a project's `CLAUDE.md` and a `~/.vect/settings.json`.

## Questions and bugs

[Support](https://vectai.org/support) answers the common ones. For a bug or an idea, open an [issue](https://github.com/seonglae/vect/issues/new/choose). Report a vulnerability [privately](https://github.com/seonglae/vect/security/advisories/new).
