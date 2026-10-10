# 2026-10-09: MCP prune and tooling

Transcript: `sessions/2026-10-09-175632-mcp-prune-and-tooling.md`

## Where it got to

- **MCP servers.** Workspace `.mcp.json` keeps sequential-thinking, context7, exa, sgai, tavily and composio. MCP tools load on demand, so they cost little context. The npx path now points at node-v24.20.0. The global notion, google-drive and notebooklm entries were removed from `E:\.claude\` files, which are not loaded anyway.
- **Active config dir.** It is `C:\Users\DELL\.claude\`, not `E:\.claude\`. Nothing in `E:\.claude\` loads: skills, hooks, statusline, plugins.
- **Installed via winget (user scope):** Node v24.20.0, Python 3.10.11 and Git 2.55. `.venv-jobtools` runs again.
- **Caveman** is now in `.claude/skills/`: caveman, caveman-commit, caveman-review and caveman-help. It auto-starts through `.claude/settings.json` SessionStart, which runs `.claude/hooks/caveman-activate.ps1`.
- **save-session** is in `.claude/skills/save-session/`. It is a PowerShell port that writes to `sessions/` (gitignored).
- **i-have-adhd v0.4.1** is enabled at project scope and always on, through the flag `C:\Users\DELL\.claude\.i-have-adhd-always`.
- **Reply sound** is global: a Stop hook in `C:\Users\DELL\.claude\settings.json` runs `C:\Users\DELL\.claude\hooks\play-sound.ps1`.

## What I tried and ruled out

- **Moving the exa, sgai, tavily and composio keys to `.env`.** Rahul reversed this. These are MCP servers whose tools load on demand, so removing them saves almost no context.
- **The original caveman and save-session scripts.** They needed Node or Python, which were missing at the time. save-session also wrote to the Obsidian vault, which CLAUDE.md forbids. Both were ported to PowerShell instead.
- **The first plugin install.** It failed because Git was missing. It worked after Git was installed.

## What is still open

- **context7 and sequential-thinking** still failed to connect after `/reload-plugins`. They need a full Claude Code restart to pick up the new Node path.
- **Synced claude.ai plugins came back after `/reload-plugins`.** These are marketing, productivity, design, desktop-commander, pdf-viewer and cowork-plugin-management. Skills went from 25 to 77, plus 30 MCP authentication tools. They used to be turned off in `E:\.claude\settings.json`, which is not loaded. Fix: add `enabledPlugins: false` entries to `C:\Users\DELL\.claude\settings.json`, or turn them off on claude.ai.
- **Unconfirmed after restart:** whether the reply sound plays and whether the caveman and ADHD hooks fire.
- **Nothing committed.**

**Goal contribution:** infrastructure only. The job tools run again (Python is back), which unblocks engine step 2 (daily radar). No direct progress on playbooks or posts.
