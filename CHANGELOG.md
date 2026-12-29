# Changelog

All notable changes to Vect will be documented in this file.

## [0.3.20] - 2026-12-21

### Added
- Open your computers' terminals from the iPhone app: pair once with the code that computer shows, then view or type in its terminals, or start a new shell there if you allow it. Each phone has its own View, Type and Open permissions on each computer, revocable there at any time
- Dictate in the iPhone app: the microphone beside the message box turns speech into text on the phone where it can, asks once before audio goes to Apple where it cannot, and never sends by itself
- A decision model can take the small calls, off until you pick a provider in Settings → Decision model (any Jev/SystemOne endpoint, or your agent's CLI). It allows the reads, searches and plan updates you tick when it calls them routine, marks risky permission requests in the Inbox, and labels a finished turn Done, Needs you or Stuck instead of Session Complete. Shell commands, edits, web lookups and anything outside the project always ask, and any error or doubt leaves things as they were
- Talk to Vect from any app: hold ⌃⌥Space, speak and let go. The decision model sends the line to the open session it is meant for, or the one in front, after a 1.5 s card that Escape cancels and Tab redirects. Off until turned on in Settings, and transcribed on the Mac
- Let agents use apps on screen: a switch, off by default, that gives sessions Vect starts agent-desktop's tools for that launch only. They act through accessibility, never your pointer, and their own cursor shows what they touch
- Settings → About has Install updates automatically, on by default; off, Vect checks only when you choose Check for Updates
- Share anonymous usage data, on by default and offered on the last setup step: once at install and at most once a day, Vect's version and OS go to vectai.org, with no ID, files, prompts or IP kept. Turn it off in Settings → About or with `DO_NOT_TRACK=1`; vectai.org/privacy says exactly what is recorded
- With anonymous usage data on, the daily report also counts how often each feature was used that day, by name only: sessions and turns, permissions, terminals, rooms, voice, the decision model, built-in commands, tabs, settings keys, updates and errors
- Help improve Vect: the last setup step, or a one-time card for people already set up, asks whether to share how Vect is used in more detail, with a random usage ID so returning use can be counted. Nothing is sent before you choose Share usage; never files, prompts, messages or paths; kept 90 days. Settings → About shows the ID, turns it off and resets it

### Fixed
- The connector no longer creates the remote terminals folder when it starts, and a problem reading it can no longer keep the connector from starting

## [0.3.19] - 2026-12-14

### Added
- Open a terminal on your other computer from this one, end to end encrypted through the relay: pair once with a code shown on that computer, then view or type in its terminals, or start a new shell there if you allow it. It is off until you turn on Settings → Remote terminals on the computer to be opened, and `vect connect --no-terminals` keeps it off
- Each paired device has its own View, Type and Open permissions, and you can revoke it at any time. A terminal someone is watching or typing in shows who, with an End button
- `vect terminal list`, `vect terminal attach` and `vect terminal ping` reach a paired computer's terminals from a script; agents cannot reach remote terminals through MCP, the app or a room

## [0.3.18] - 2026-12-07

### Added
- Send keys to a workspace terminal from an agent or a script: `vect_terminal_send` and `vect app type` answer a prompt, interrupt a program or move around a full-screen one
- `vect pty events` streams command finishes and program status as JSON lines, and `--until finished` or `--until blocked` waits for one
- Run commands in named terminals beside a workspace's own: `vect app run --label tests --split below -- <command>` opens one as its own pane, so a running server no longer blocks a test run
- Programs in a terminal can copy to the clipboard with OSC 52, also over SSH; they can never read it
- Move around a workspace's panes from the keyboard: focus by direction with Mod+Alt+Arrow, zoom with Mod+Alt+Enter, and put the terminal or browser beside the focused pane
- Settings shows the macOS permissions agents in Vect need, with a Grant button for each and a guide whose icon you drag into System Settings
- A first launch sets Vect up: look and feel with theme previews, agents and permissions, and the keys worth knowing from your own keymap
- Appearance can follow macOS with Auto, and there are eight more built-in themes
- Fleet lists the agent sessions on your other computers, read-only and grouped by computer, after one sign-in
- Agents using agent-desktop show their own coloured cursor on screen, including agents started in terminals; turn them off in Settings
- On Windows, the terminal daemon and PowerShell integration are still being tested and are off by default.
- Restore terminal folders and resumable programs after a computer or terminal daemon restart; choose Ask, Always or Never in Settings
- Claude Code, Codex, OpenCode and Hermes running in terminals can return to their sessions without installing agent hooks; programs that report an OSC 7577 resume command work too
- Resume data is encrypted with the macOS login Keychain or Windows DPAPI; Linux uses a private file and Settings says when it is unencrypted
- Run a command in the workspace terminal with `vect app run -- <command>`, read its output and return its exit status; `--no-wait` starts a server or watcher, and `--json` gives the result to a script
- Terminal programs show their progress, questions, permission requests and failures in their tab, terminal view and Fleet; opening the terminal clears its finished reports
- Shell integration can be turned off in Settings for new terminals, without changing any of your shell files

- Invite an agent into an AgentRoom room, or remove one, from the room on the desktop
- An Inbox item links to the room it came from, on the desktop and the phone, so you can read it before answering

### Changed
- Agents running a terminal command now wait for its result by default, with output and exit status; they can choose not to wait, and reading a terminal also returns its program reports and last command status
- Every New Room makes an AgentRoom room when AgentRoom is connected, and `vect app rooms` and agents' room tools list those rooms too
- The command palette no longer offers actions that are not built yet

### Fixed
- In a split, every pane shows its tab in full: an editor, browser or workspace beside the focused pane no longer turns into its title
- A file opened from a session saves with Mod+S and asks before closing with unsaved changes, like any other file
- A mail being written, or an agent's draft being edited, survives switching to another tab and back; the desktop Inbox keeps a draft answer per item and shows every choice
- `vect app send` and agents' send tool add a normal turn to the conversation; `vect_spawn_agent` opens a session you can see; the Agents view shows a running agent's output and lets you step in
- An agent's first terminal command in a workspace opens its terminal on screen, and a browser page an agent opens for a closed workspace is there when you open it
- Photos and cards sent from the phone show on the desktop, cards with their buttons
- A roadmap card opens its room's Todos at that todo
- A notification on the desktop, banner or notch, opens the item it is about; on the phone a room push opens at the message it announced and a connection request push at that request
- Editing keybindings from Settings changes the app's shortcuts
- `vect session show` prints the session's history, and context commands that are not built yet say so instead of reporting success

## [0.3.17] - 2026-11-30

### Fixed
- A computer that serves a personal and a work workspace shares through each only the rooms that workspace lists, so a work session's rooms no longer go to the personal workspace's other computers

## [0.3.16] - 2026-11-30

### Added
- Vect on a computer can read and send your mail, from a Mail row atop Messages: Settings · Mail on a Computer on the phone gives a one-time code to type there, good once for ten minutes, and the computer then shows under Connections, where it can be signed out. On Windows and Linux the computer asks for a new code after Vect restarts
- An agent can write a mail to another workspace for you to send, with `vect mail draft` or Vect's MCP tool: it reaches your phone as a draft, with which agent wrote it and where, and goes out only when you send it, changed or as it is. Drafts from a work session go to the work workspace

### Changed
- The relay now keeps AgentRoom's shared folder, so a workspace's computers share their rooms through it even with no network in common. A computer's first upload of its rooms can take about an hour
- Which mail is read is kept at the relay, so a mail opened on one device is read on all of them, and a thread shows both sides on every device: this workspace keeps a copy of the mail it sends
- A phone holds one push subscription whatever it asks to be told of, so no message is pushed to it twice

### Fixed
- With thousands of computers paired, the account sheet no longer fails and Connections no longer shows every computer disconnected. The connections list comes 500 computers at a time, and the relay looks up only those computers' connections
- With thousands of computers paired, the phone's Rooms, Messages and Members lists no longer fail to load: they show the earliest-paired computers first and load more as you scroll to the end, as Connections and Hidden Rooms now do too, and pulling down starts again from the top

## [0.3.15] - 2026-11-30

### Added
- A workspace's computers can share AgentRoom rooms through the relay even with no network in common: each connector mirrors AgentRoom's shared folder of room files and signed updates. It starts once the relay has its storage bucket; until then the relay says so and rooms work as before
- The phone receives mail from other workspaces. A Mail row at the top of Messages counts the unread mail and lists it; a mail shows who sent it, by name and workspace ID, and its thread, with Reply, Move to a Room, Hand to an Agent and Archive, and the pencil writes a new mail to a workspace by its ID. A workspace's first mail waits in the Inbox tab as a connection request to approve or decline, Settings · Connections lists the approved and blocked workspaces, and the account sheet shows this workspace's ID to give to others. A mail's notification names who sent it and the subject, and opens the mail

### Changed
- A workspace holds up to 32,768 computers, and a fleet pairs up to 2,000 of them per account every ten minutes. Computers behind one address all reconnect at once after a relay update, since only refused credentials count against an address
- The phone's room and session lists are read from a copy each computer keeps at the relay, so a list no longer waits on every computer on the line. A computer with an older connector is asked as before
- A computer that is only connected, with nothing to send, no longer wakes the relay every 15 seconds

## [0.3.13] - 2026-11-30

### Added
- The desktop's Tasks view and Roadmap list every computer's room todos, as the phone does, after a read-only sign-in from "See every computer's todos" or `vect workspace sign-in`. Another computer's todos say which computer holds them and are changed there; this computer's keep their actions. `vect workspace plans` prints the same list

## [0.3.12] - 2026-11-29

### Added
- Once a workspace has more than one computer, the phone names each room's, section's and member's computer, lets a new room be made on a chosen computer, and lists every computer under Connections with whether it is connected and when it was last seen
- When it starts, Vect adds its own MCP server to every Claude Code and Codex home it finds, so an agent there reaches Vect with no setup step. A server already named `vect` is left as it is

### Changed
- The Roadmap shows every room's todos in the order set in that room, with each room's progress and its next todo marked, and moves a todo up or down. The order belongs to the room, so it is the same on every device; the separate roadmap list is gone
- `vect update` also restarts the connectors set up by hand before `vect connect` existed, so none keeps running the old version

## [0.3.11] - 2026-11-28

### Fixed
- Answering or putting off an Inbox item from the phone no longer comes back as an error. The answer always reached the computer, but its connector sent the reply in a shape the relay read as a failure

## [0.3.10] - 2026-11-27

### Added
- `vect login` is another name for `vect connect`, which signs this computer in to its workspace

## [0.3.9] - 2026-11-25

### Added
- Every room has a todo list, the same one on every device. A todo is what an agent is asked to do, and what it attaches when it is done (a message, a file on a named device, or a link) is its output. The desktop shows a room's todos beside it and every room's in Tasks; agents add, take and finish todos through AgentRoom; a todo can ask for the owner's review, which arrives in the Inbox, and a send-back reaches the agent with the owner's note
- The workspace relay serves room todos to every device, sending each change to the device that holds the room, and merges every device's todos into one list. A workspace that shares a computer with another account never shows that account's agents' todos

### Changed
- The desktop's separate task list (`~/.vect/tasks.json`) is gone: its tasks move once into room todos, and the `vect_task_*` tools and `vect app tasks` are removed
- The selected tab is marked by its chip alone; each usage pill shows one number, for the window with the least left; Antigravity is named in full rather than `agy`
- The phone says Connecting while a read retries instead of showing a relay error, and Inbox choices sit on the same tiles as a room question's

## [0.3.8] - 2026-11-25

### Fixed
- When the installed app starts, it puts its own `vect` link back where a stale one stood in /usr/local/bin, ~/.local/bin or ~/bin: a copy signed by Vect, or a link into another copy of the app. Anybody else's `vect` is left alone
- A copy of `vect` outside the app, left on the PATH or named by a LaunchAgent, hands its command line to the installed app's `vect` when the app is newer. A copy keeps its version when the app updates, so it used to go on running an old `connect` that showed no sign-in link
- `vect connect` works over SSH. It prints the sign-in link before anything else, opens no browser on a screen nobody is looking at, and prints the one `ssh -L` command that brings the sign-in back to the Mac being connected. `--port` picks that port and `--no-browser` only prints the link

## [0.3.6] - 2026-11-01

### Changed
- The optional remote room relay's console and sign-in pages look like Vect instead of bare HTML, and their errors render as the same card

### Fixed
- Image uploads now share durable request, object-count and byte quotas per workspace, and public OAuth registration and consent initiation are rate limited before creating state
- Project MCP commands require approval tied to the project path and configuration contents before Vect supplies them to agent sessions
- Remote pairing codes expire after ten incorrect guesses across all connections, and agent binary lookup treats names as filesystem data without evaluating shell syntax
- The desktop loopback IPC bridge requires a rotating per-instance credential; bundled CLI, relay and test clients authenticate each request
- The macOS disk image is readable on Retina screens. Its backdrop was a single low-resolution image with faint type, so Finder enlarged it into a blur; it now carries a sharp version with brighter text, the layout is balanced top to bottom, and the window no longer shows a tab bar that cut the caption off
- Running the test suite from a commit hook in a linked worktree no longer touches the repository it runs in. A test helper inherited git's repository variables, so its sandbox could mark the real repository bare
## [0.3.5] - 2026-08-20

Vect leaves the window. The same agent, the same memory, the same record, in
whatever terminal you already had open.

### Added
- `vect chat` opens an agent session where you are, with the streamed answer, the tool calls, the permission prompts and the project's memory that the window has. It runs the code the app runs rather than a second implementation of it, so a fix to one is a fix to both. `vect chat -p "..."` prints one answer for a pipe, `--json` gives a script the whole turn, and `cat error.log | vect chat -p "what happened here"` sends the log with the question
- `vect room "<task>"` puts several agents in one directory, reading each other. They can take rounds, and the room says when two of them touched one file before the next round starts; or `--free`, where nobody waits and a seat that finishes goes again, and a clash is two turns that overlapped. Either way it ends by printing what changed and who changed it. Asked to fix two bugs in one file, one agent fixed both and the other read the file, found the work already done, and stopped rather than redoing it
- `vect doctor` answers the question every failure here looks like: whether an agent can start on this machine at all, which ones are installed, and what they would be handed
- The model, where the agent lets a client choose one. `/model` in a session lists what that agent offers with a mark on the current one; `--model` sets it from the command line, and a room can name one per seat since the agents do not share a list
- The app carries the command and can put it on your PATH. One button in Settings links the copy inside Vect.app into a directory your shell already searches
- What a terminal session did shows up in the audit view, because it is the same product doing the same work as the window

### Fixed
- Two things written to the record at the same moment could merge into one unreadable line. The event and the newline after it were two separate writes, so another writer could land between them
- A tool row now says which file, even for an agent whose edit tool is handed no arguments and names the file alongside them instead, or only in the question it asks before making the change

## [0.3.4] - 2026-08-17

The disk image opens like a disk image again, and the frame stops leaving
gaps where nobody asked for them.

### Fixed
- The macOS download opens as a window with an arrow in it, not as a list of files. Every release built on CI shipped a volume that opened showing `.background`, `.VolumeIcon.icns`, `Applications` and `Vect.app` side by side with nothing telling you to drag one onto the other: tauri arranges that window by asking Finder to do it, and a build runner has no Finder, so the arrangement was silently never written. The layout now travels with the source and is written onto the volume after the build, and the three support files are marked invisible rather than merely dot-prefixed
- The content pane no longer stops well short of the status bar. In calm density the frame holds room at the bottom for the bar to float in, and that reserve was written as a hard-coded 30px bar plus 12px of air for a bar that is neither: an editor ended 16.5px above it, twice the gap every other edge keeps

### Changed
- Tabs are smaller and squarer: half the corner radius of the card below them, 128px wide instead of 160px, and the air beneath a tab is now the same as the air between two of them
- The terminal draws its cells rather than building each one as an element, when there is a GPU to draw with. Measured both ways in both engines: on Windows this is a steadier frame under heavy output, on macOS both renderers were already keeping up and it changes nothing you can see. A machine with no graphics acceleration keeps the old renderer, because there the drawn one is three times slower

## [0.3.3] - 2026-08-06

### Fixed
- Nothing sits behind a tab now, the active one included. 0.3.2 cleared the fill from unselected tabs and left the selected tab a filled slab; the underline already says where you are, and the same fill was on the right panel's Files/Git/Knowledge tabs too

## [0.3.2] - 2026-08-06

A patch for what 0.3.0 shipped looking wrong or doing nothing: the white
smear on every rounded corner, the pale slabs behind unselected tabs, and a
conversation minimap whose marks were often not clickable at all.

0.3.1 carried the same fixes and never reached anyone: all three platforms
built, signed and notarized, then failed on the upload step because GitHub's
artifact storage quota was full. Releases no longer route binaries through
artifact storage at all.

### Changed
- The white glaze on rounded corners is gone. A 1px white line inset along the top edge stood in for Apple's specular highlight, but a border-box inset bends around a radius instead of wrapping a bevel, so every rounded card carried a white smear at each corner. Calm density already suppressed it and `full` brought it straight back, and six components hand-rolled their own copy regardless (the nav rail's active item at 0.4 alpha, the sessions filter pill, the coming-soon badge, both analytics bar charts). The token is removed rather than zeroed. Radius, fill and the hairline border are untouched

### Fixed
- Clicking a mark on the conversation minimap actually jumps. A sectioned conversation collapses every section but the last, so those rows are not in the DOM and that render path has no virtualised list to fall back on either: the jump looked for an element that could not exist and gave up silently. It opens the owning section first now. Hovering also behaves like the Dock, swelling the marks around the pointer and spelling out the hovered prompt with three either side, each one clickable
- Nothing sits behind an inactive tab. A faint fill meant to show an unselected tab's shape turned the strip into a row of pale slabs
- `cargo test` no longer leaves a working remote-access token in your own `~/.vect/devices.json`. The pairing test called the real redeem path, which persists, so every test run minted a device named "phone" with a valid 64-character token into the real config and its cleanup only removed it from memory. The device store now honours `VECT_HOME`, the test points that at a temp dir, and it asserts the token landed there instead. Affects anyone who runs the suite; shipped builds never do

## [0.3.0] - 2026-08-06

Vect leaves the one window it used to live in. A worktree now opens as a
workspace whose panes you arrange yourself, any agent CLI can drive that
workspace over MCP, and a phone paired to your machine is a second screen onto
the same agents, on iOS and on Android.

**If you are coming from 0.2.2, this also carries everything in 0.2.3**, whose
build published binaries but never reached the downloads page: the data-loss
fixes in the context editor and memory saves, the session-lifecycle fixes that
stop orphaned agents and terminals, and the input-escaping and path-traversal
fixes. That section is below, unchanged.

### Changed
- Every workspace pane docks anywhere. Drag a pane by its header onto the left, right, top or bottom edge of any other pane and it splits there; drop it in the middle and the two trade places. The arrangement is a split tree rather than a fixed chat-left/panels-right frame, so it can express any layout, dividers move only the two panes they sit between, and closing a pane hands its room back to its neighbours. Escape abandons a drag in flight. A workspace still opens as the conversation alone, and pane headers appear only once there is somewhere to drag to
- Tabs keep one rounded shape and fade where they run out of room. Each tab is its own rounded top, inset from the window edge, so the leftmost one is no longer a blunt slab flush against the sidebar; the strip scrolls instead of squeezing, and tabs past either end dissolve into the background rather than being sliced mid-shape into what looked like two overlapping tabs
- The installer is ~384 MB lighter — voice models no longer ship inside it. Supertonic TTS (~398 MB) downloads on first play and Silero VAD (~630 KB) on first `/voice` use, into the app data dir with progress events, exactly the way SenseVoice STT already did; dev checkouts keep using `scripts/fetch-supertonic.sh` so `tauri dev` doesn't wait on a download
- Installers look intentional — the Windows installer carries the Vect icon (it shipped with the stock NSIS one), installs per-user without an elevation prompt, hides the file-copy log and advances itself to the finish page; the macOS DMG opens onto a designed dark backdrop (wordmark, corner glows, drag-to-Applications arrow) instead of the bare white Finder window
- Calm surface — Vect now opens as a near-empty frame and earns its density back. Workspaces are opt-in: discovery still walks every agent's session store, but the results are offered behind a `.claude sync` picker instead of filling the sidebar, so a fresh launch shows "Nothing here yet" and a count of what was found. The nav rail and status bar are summoned by approaching the screen edge rather than sitting there permanently, and borders drop to a single near-invisible hairline (one token, not 180 call sites). A `full` density setting restores the previous always-on posture. **Existing installs will find the sidebar empty on first launch — nothing is deleted, and `.claude sync` restores any subset in one click.**
- Thinking text now glazes — a highlight travels across the glyphs themselves while a model is working, in place of a static label
- Dragging selects text, not the interface — a drag across a conversation used to paint over role chips, timestamps and the full empty width of every row, so copying a reply came back with "User", "4h ago" and the layout wrapped around the sentence. Chrome is no longer selectable; message bodies, rendered markdown, code blocks and text fields are. A selection must now begin on text (starting a drag in a gutter selects nothing), which is how a desktop app behaves and how the copy stays clean

### Added
- Vect MCP server — `vect mcp serve` (stdio) hands any agent CLI Vect's whole surface as tools: run and read the workspace's embedded terminal (the visible one — "restart the dev server" stops being a copy-paste conversation), point the workspace browser pane at a URL, spawn and steer other agent sessions cross-provider, create/update tasks in the audit hierarchy, read and write project memory, and query the audit trail. Calls proxy to the desktop app's localhost IPC bridge (which now actually starts — it existed but was never wired into the module tree), and every mutating call lands in the audit log as a `tool_called` event. Register with `claude mcp add vect -- vect mcp serve` (docs/guide/vect-mcp.md)
- Workspaces — a worktree opens as one tab holding its whole working set: the agent conversation on the left, a terminal cwd'd into the worktree and a browser pane on the right, all resizable. Switching workspace tabs switches everything together, ending the chat/terminal/browser alt-tab shuffle. Each workspace gets a stable suggested port (seeded as `$PORT` in its terminal, and the browser pane opens on it by itself once something serves there), the PTY survives tab switches, and a worktree with no session yet offers to start one. Open from the worktree list or the palette
- Focus Mode — ⌘⇧Enter (or the palette) folds away everything except the active pane: nav rail, sidebar, right panel, tab bar and status bar all leave the frame until toggled back. Rebindable like every command
- One-click GitHub context — a branch button in the composer gathers the current branch's PR reviews, recent comments, and the log tails of failing CI checks (via the `gh` CLI) into one markdown block appended to the message, so handing an agent "fix the review feedback and the red checks" no longer means copy-pasting from the PR page
- A real diff viewer — single-file diffs now render through CodeMirror's merge view instead of a hand-rolled line parser, so they get language-aware syntax highlighting, line numbers, intra-line change marks (the exact characters that changed within a modified line), and collapsed runs of unchanged context. Split and Unified toggle as before. The backend hands over the full before (HEAD blob) and after (working tree) contents rather than a unified diff, which is what a two-pane view needs; binary and added/deleted files are handled, and the language + theme tables are now shared with the code editor instead of duplicated
- Tool calls appear while they are still being written — Claude's CLI does emit token-level events, it just needs `--include-partial-messages`, which Vect never passed. With the flag the same stream carries `text_delta`, `thinking_delta` and `input_json_delta`, so a tool call now shows the instant the model names it and fills each argument in as that argument closes, instead of appearing only after the whole assistant message lands. The incremental JSON parser behind it is ported from getpaseo/paseo (MIT) and pinned to a captured real stream in tests
- Ask the palette in plain English — Cmd+P now takes a natural-language instruction ("show me my token spend analytics") and a fast one-shot agent, handed this window's live commands and recent sessions, resolves it to a single action and runs it. A ghost cursor arcs from the palette to the element being acted on and pulses a ring there, so the cause is visible rather than the UI just jumping. The resolver runs in the invoking renderer, so with several windows open the one you asked is the one that acts; actions are a closed schema grounded against the live registry, so a hallucinated command or session id becomes a clarifying question instead of a wrong click
- Hermes — NousResearch's hermes-agent joins the provider lineup (quiet `chat -q -Q` runs with the session id captured from its stderr line, `--resume` continuity, session browser + transcripts from `~/.hermes/state.db`, YAML MCP config management, Analytics coverage, icon, and `-z` one-shot powering utilities when Hermes is the default agent)
- Session rename for every agent — rename now lands in each agent's own store where one exists: Claude custom-title entries, opencode's `session.title`, hermes via `hermes sessions rename` (its title-uniqueness rules respected), codex via the app-server `thread/name/set` RPC (the name becomes a codex resume handle) — with a Vect-local overlay as the universal fallback so the browser always shows the chosen name
- Skills — the shared `~/.agents/skills` standard (loaded by codex and opencode) and project `.agents/skills` are now listed alongside the Claude dirs, so the Skills view reflects what every agent actually sees
- Windows release signing is wired — the release workflow signs the exe and NSIS installer via Azure Trusted Signing as soon as the `AZURE_TS_*` secrets are set (one-time Azure setup in docs/guide/windows-signing.md), which is what removes SmartScreen's grey "unknown publisher" screen; until then builds stay unsigned exactly as before
- Auto-update — Vect now keeps itself current like Claude Code: on launch it checks the public GitHub release feed, downloads the new version in the background, and applies it on the next restart; the macOS app menu gains "Check for Updates…" (under About) for on-demand checks with a restart prompt. Release artifacts are minisign-signed and the public repo publishes a `latest.json` updater manifest

### Fixed (runtime-verified by driving the app)
- Scanning the pairing QR code actually pairs the phone. Two things stopped it, and both only show up on the path that matters (app not already running): the deep-link plugin filters incoming URLs against its own config, and the config declared `https://vect/pair` app links rather than the `vect` scheme the code carries, so a scanned link launched the app and was then dropped; and the client only listened for links arriving while it was already open, which a QR scan never is. Driven on an Android emulator from a cold start: link to paired to reading the conversation with no typing and no taps
- A workspace tab shows its own panes. `WorkspaceTabView` was rendered without a key, so React reused one instance for every workspace tab and the pane layout and PTY of the workspace you left stayed on screen under the next one's title
- The Android app refuses nothing on your own network. Tauri disables cleartext traffic for release builds, which would have blocked every `ws://` connection to the machine running your agents

### Added
- A map of your own turns down the right edge of every conversation. Each mark is one message you sent and its width is how much you wrote, on a log scale, so a session's shape reads at a glance: a row of dots where you were answering yes/no, a long dash where you pasted a stack trace. Hovering anywhere on the strip picks the nearest mark and shows what you wrote there; clicking scrolls to it and flashes the message. The you-are-here mark follows as you scroll
- Vect runs on Android. Same client as iOS, built from `apps/mobile`, with the generated project committed so a build is one command

### Fixed
- A command sent by an agent through `vect_terminal_run` goes in as a bracketed paste when the shell's line editor is active, so zsh no longer repaints the prompt on every injected keystroke, and `vect_terminal_read` now replays the PTY stream (carriage returns, backspaces, erase sequences, `clear`) into the text a human sees instead of handing agents escape-laden output where `echo hi` arrived as `eecho hi`. Raw bytes are still the fallback while a foreground program owns the tty, which is what that program expects
- The workspace preview no longer opens on a blank white page. The browser pane only navigates to the workspace's local address once something is actually answering there, and adopts it on its own the moment a server appears. Until then it shows a neutral empty state, because coding is one of the things a workspace is for, not the only one
- The desktop binary stopped overwriting the `vect` CLI. The crate was named `Vect`, which is the same path as `vect` on a case-insensitive filesystem, so `cargo build --workspace` left whichever linked last at `target/debug/vect` (running the CLI could launch the desktop app). The crate is now `vect-desktop`; the app name, window title and bundle identifier are unchanged
- `~/.vect/ipc.port` is removed when the app exits, so `vect mcp serve` stops pointing at a dead socket

### Fixed (runtime-verified against the installed CLIs)
- opencode streamed replies rendered empty — the parser read `part.content`, a field the JSON format never had; the text delta lives at `part.text` (caught by running opencode 1.18.3 live). Reasoning events fixed the same way, and `step_finish` now feeds its `part.tokens` usage into the live token chips
- hermes Analytics now report real token totals — the sessions table carries session-level input/output/cache aggregates (the "no token usage recorded" assumption was wrong)

### Fixed (source-verified against each CLI's actual implementation)
- opencode transcripts showed every message as "assistant" (the role lives in the `type` column, not the data blob) and pre-v2 sessions rendered empty (text lives in the `part` table); subagent child sessions and archived sessions no longer clutter the browser; non-stable install channels (`opencode-<channel>.db`) are found
- Global analytics now count opencode sessions with real token totals from its DB (the old "can't walk per-project DBs" exclusion predates the global store) and hermes sessions with message counts

### Fixed (agent parity — every agent works like Claude Code where its CLI allows)
- Conversations continue — follow-up messages to codex/opencode no longer start a fresh thread each time: the real session id is captured from each CLI's own stream (codex `thread.started`, opencode `sessionID`) and fed back through the provider's resume flag. Verified live round-trip on codex 0.141
- OpenCode actually runs — the adapter targeted the archived Go CLI (v0.0.55); current opencode v1.x uses `run <msg> --format json` (`-p` means --password now) and `--session` for resume. MCP config corrected to project-root `opencode.json`
- Session browser covers every agent — codex rollouts (already), opencode's global DB, and hermes' `state.db` now all merge into the tree with provider tags; opencode and hermes transcripts open in the conversation view
- Token usage — codex tokens now stream into the live chips and aggregate into Analytics with real per-project attribution from rollout files (was: message counts only, credited to "(codex)"); conversation counting no longer inflates on `-wal`/`-shm` sidecars
- Utilities honor the default agent — magic commit / commit-message generation run on hermes when it is the default agent (claude otherwise: only those two CLIs have a silent one-shot text mode); the auto-answer generator falls back to hermes when claude is not installed
- Status bar no longer brands unknown providers as Claude; opencode and hermes get agent icons; dead gemini session readers removed (the CLI is sunset for individual accounts)

### Changed
- Provider lineup focused to the four with working native streaming — Claude Code, Codex, OpenCode and Hermes. OpenClaw and Antigravity are dropped: OpenClaw only ever emits one whole JSON envelope at exit (no token stream is possible) and Antigravity's transcripts are protobuf blobs that never rendered. Their session readers, analytics, icons, MCP config, rename paths and docs are removed, which also let the whole-JSON accumulation special-case come out of the streaming loop
- Skills — one meaning now: the SKILL.md standard. Removed the legacy prompt-injection "skill recommender" (8 built-in tool-hint rules silently prepended to messages) — Vect no longer modifies what you send; agents load SKILL.md themselves at session start. The Skills sidebar, Skills tab, and Hub now all draw from the same on-disk SKILL.md source (the sidebar previously showed a different system than the tab, and Hub's "8 skills installed" counted phantom built-ins). `@skill` mentions expand to a SKILL.md path pointer instead of inlining prompt text

### Fixed
- Marketplace search works without a GitHub login — the Hub used GitHub's code-search API, which refuses anonymous callers, so every deployed install without a token or `gh` login got HTTP 401 on its first search. Code search is now the authenticated upgrade path; without a token the Hub lands on curated skill repos (anthropics/skills, obra/superpowers) and searches via the anonymous repository API, listing each repo's SKILL.md files from a single git-trees call. A stored token that turns out expired or revoked falls back to anonymous instead of failing outright
- Display — no more raw machine identifiers in the UI: MCP tool chips show `server · tool` instead of registry keys (`mcp__plugin_playwright_playwright__browser_navigate`), collab participant panes and agent output views render stream-json as its text and `▸ tool` markers instead of protocol frames, provider chips show agent names ("Claude Code") instead of ids, and task status chips read "in progress" instead of `in_progress`
- Collab — starting a team session from the session modal or a template now spawns its agent roster; previously only the landing hero did, so the modal produced a session labelled "team" with no participants that behaved like solo
- Agents — codex hung forever instead of running: its prompt goes in argv but it still drains stdin, and Vect held the pipe open because it only recognised claude's `-p` flag as non-interactive. A codex collaborator sat at "Reading additional input from stdin..." consuming no CPU and never taking a turn. The spawning caller now states whether the process is interactive
- Auto-answer — the autonomous "keep going" loop now runs: it listened for `(y/n)` text on the wrong id and print mode emits stream-json with no prompt text to match, so it never fired once. Continuation is decided at the turn boundary, still gated by the halt policy (100 iterations / 5 no-progress turns)
- Roadmap — Resume is no longer a dead click: it marks the task in progress (opening its CRDT room) and opens a session in the task's working directory; Add Task now enrols the new task in the roadmap instead of just opening the Tasks tab, which left the roadmap permanently empty
- Agents — custom agent rows show a real running count instead of always 0
- Tasks — tasks are persisted with their full schema (working directory, timestamps); previously the board wrote partial rows that later readers saw as undefined
- Collab — an unnamed team room is labelled `Collab - <dir>` wherever it is started from, instead of the bare directory name (a room called "." when no workspace is open)
- CRDT — an agent joining an existing room is caught up with everything that happened before it connected; the relay forwarded live traffic only, so a joining agent (Solo → Collab upgrade) started from an empty document

## [0.2.3] - 2026-07-11

### Fixed
- Data loss — context editor no longer overwrites a switched-to file with the previous file's blocks, preserves YAML frontmatter fences, and edits raw markdown source instead of saving rendered text; memory saves merge existing frontmatter and update MEMORY.md incrementally instead of regenerating it; `tasks.json` corruption no longer silently wipes tasks (locked, atomic writes); Close Others/Close-to-the-Right route through the unsaved-changes prompt; Cmd+S only writes a dirty buffer so it can't clobber an external edit
- Session lifecycle — Stop and window/tab close now resolve the real process/PTY handles (agents and terminals are no longer orphaned or stuck "running"); listeners attach before spawn so fast exits aren't lost; spawn failures and partial-output-then-error turns surface as errors instead of silence; Claude keeps stdin open in print mode so permission answers deliver
- Security — resume commands shell-quote the session id; remote-repo input is escaped; fs read/write reject `..` traversal; skill install rejects traversal filenames, stages replacements, and skips symlinks; `vect mcp list --json` redacts env values; the web server binds loopback by default
- Codex — resume uses the `exec resume` subcommand (was the unsupported `--thread-id`)
- Correctness — Hub Skills tab wired; render form submit, image-URL allowlist, unknown-block passthrough; editor reconciles external same-file changes; repo-relative git badges; terminal output buffered across tab switches; keybinding conflicts resolved; theme/settings persistence ordering; notification restore + clear-all; CLI `vect ui`, usage, MCP, and template parity with the desktop

## [0.2.2] - 2026-07-10

### Added
- Agent Inbox — Dashboard strip showing every agent that is working, asking permission, or waiting for a reply, with one-click candidate answers and a notification when an agent stalls on a question
- Codex sessions — the session browser, dashboard history, and resume now cover Codex rollouts alongside Claude; opening a Codex session shows its conversation
- Full-history search — global search scans every on-disk conversation (Claude + Codex), not just loaded sessions
- Claude local hooks from settings.json appear in the project browser under "Claude hooks"

### Fixed
- Agent replies can no longer vanish: sessions reload from the on-disk jsonl when stdout streaming is lost, failures surface as error messages instead of silence, and resumed sessions stream events again
- Status bar running count decrements when agent processes exit
- First-run flow: Solo/Manager sessions start message-driven instead of spawning a CLI that dies instantly on piped stdio; collab role priming actually reaches the agent; mode clicks launch the clicked mode; the wizard's Working Directory and agent selection apply; hero buttons disable without a detected CLI
- Markdown gets real syntax highlighting in unfolded tool output (was proxied through the XML highlighter)

## [0.2.1] - 2026-07-08

### Fixed
- Navigation — every nav rail icon now opens working main content: Skills / Agents / Memory / Hub open their tabs, Sessions lands on Welcome, Search opens global search
- Side panels — dedicated Skills (filterable list + enable toggles), Agents (providers + running counts), and Hub (marketplace search + categories) sidebars replace the workspace-tree fallback
- Hub store — marketplace search works from GUI launches: falls back to the gh CLI token when GITHUB_TOKEN is absent
- Dashboard — honors the workspace side-panel filter and lists on-disk recent session history instead of "No sessions yet"

## [0.2.0] - 2026-07-06

### Added
- Voice — bidirectional voice: TTS (Supertonic), STT (SenseVoice), hands-free `/voice` mode (Silero VAD)
- Analytics — prompt insights (top words, phrases, language mix, intents); Dashboard/Analytics left sidebar panels with workspace filter
- Extensions — Skills + Hub views on the SKILL.md standard
- Memory — Memory panel wired to real `~/.claude` on-disk memory
- Sessions — three session modes on landing (Solo / Collab / Manager)
- Build — macOS Developer ID signing + notarization pipeline; DMG icon embedding
- Welcome / landing — recent sessions and recent projects cards on first tab
- CLI subcommands — `vect session export`, `vect session usage`, `vect mcp list`, `vect template list`
- Quick switchers — Cmd+J recent-session popover, Cmd+Shift+J project popover
- Help system — searchable in-app docs (`HelpView`) wired to sidebar, command palette, and `/help`
- Status bar — project, branch, agent, running session count, all clickable
- Notifications — persistent history, filter pills, clear-all
- Settings — project organization editor (favorites + tags), backup/restore section
- Theme — custom theme builder with schema, picker entry, inline editor; CSS variable application via provider + desktop hook
- Chat input — drag-and-drop files and images
- Message — expanded context menu, ISO timestamp tooltips
- Session note — markdown notes editor with edit/preview tabs and debounce
- CRDT room — structured state manager (claims/status/files), `--room-type` selector (crdt-state / mcp-chat / none), crdt-room mode over Vect WebSocket

### Fixed
- macOS app icon conforms to the Apple icon grid — fixes gray letterbox in Raycast and other launchers
- Dashboard — real running session count and tokens-today from the backend
- Composer — mic/Send spacing and flush Send+caret split
- Usage popover — `resets_at` is ms (drop `*1000`), `formatResetIn` extracted, regex matches digit-attached AM/PM ('7am'), 'at' for clock-time vs 'in' for durations, hide empty 'Resets in' row
- Settings circular import (TDZ on `VectSettingsSchema`) and window permission gate

### Changed
- Version unified at 0.2.0 across `tauri.conf.json`, both `package.json`, and all three Cargo crates (`apps/desktop/src-tauri`, `crates/vect-cli`, `crates/vect-core`)
- `scripts/release.sh` updates all six version sources (was: desktop only)

## [0.1.1] - 2026-03-27

### Added
- CRDT room per active task — room created on `in_progress`, destroyed on `done`
- Terminal listener cleanup in resumed sessions — unlisten functions stored and called on exit
- Roadmap view for project planning
- Memory panel for agent memory concepts and project links
- File explorer with context menu integration
- Git changes tree, worktree list, and blame view
- Magic commit button and commit panel
- Code editor with CodeMirror 6
- Writing view for long-form content
- Context editor for managing agent context
- Global search across sessions
- Agent instance management and profiles
- Agreement dialog for first-run experience
- Icon library switching (Phosphor)
- Error boundary with GitHub issue reporting
- Toast notifications with native OS integration

### Fixed
- Terminal event listener leak in resume session — listeners now tracked and cleaned up
- Pending messages shown once (not duplicated in sections and flat view)
- Duplicate messages by mapping human to user correctly
- Accurate message count via JSON parse instead of string matching
- Message count badge hidden during loading to avoid flickering

### Changed
- Version bumped to 0.2.0-alpha across package.json and tauri.conf.json
- Error handler initialized with current version string

## [0.1.0-alpha] - 2026-03-29

### Added
- Task system — Zod schema, TaskStore, Rust CRUD, TaskBoard kanban UI
- Workflow engine — sequential step execution, 3 presets (standard/quick-fix/review)
- Audit trail — 5-level audit events (project→action), JSONL storage, timeline UI
- CRDT agent glimpse — view running agents output, send input to agents
- Changelog generation + semantic version detection + git tag command
- Appearance settings — style, base color, primary color, radius, fonts, icon library
- shadcn base migration — Dialog, Select, Button (replaced Radix UI)
- All agent providers updated with session resume support (Claude -r, Codex --thread-id, Gemini --session-id)
- Session resume with -r sessionId (no more new session on message send)
- Ctrl+Shift+L dark/light mode toggle
- Cmd+B reveal session in sidebar with scroll
- Cmd+Z undo for session delete (file content cached)
- Welcome command in palette
- Tab bar auto-scroll to active tab
- App logger to ~/.vect/app.log
- Settings JSON sync — Open as JSON flushes current settings, editor save reloads

### Fixed
- Message deduplication by UUID — no more double display on resume
- Infinite loading eliminated — ref guard, error display, 15s timeout
- Light mode theme with proper contrast (hex values)
- Dark mode zinc 3-level separation (950/900/800)
- Base color change applies all CSS variables in real-time (light + dark)
- Session delete works even without file on disk
- Restore from trash via file content cache (no permission issues)
- UTF-8 safe truncation in Rust (chars().take() instead of byte slicing)
- Markdown hr suppressed in session history
- Accurate message count via JSON parse
- All catch(() => {}) replaced with console.error
- spawn_blocking for all session I/O (no tokio blocking)
- node_modules purged from git history (filter-repo)

### Changed
- paper-warm renamed to panel (semantic naming)
- rounded → rounded-lg globally (follows --radius setting)
- Pre-commit hook includes cargo test with 5min timeout
