# Running from GitHub (phone or web session)

A session started from the repo (Claude Code on the web or mobile) sees only committed files. It does NOT have: uncommitted or ignored files (`.env`, `.mcp.json`), user-level `~/.claude/`, MCP servers or API keys.

## Rules for those sessions

- Skip the global-file reads. Work with relative paths from the repo root.
- Good phone work: `study` on a pasted source or a URL WebFetch can read, drafting posts, editing notes, reviewing drafts, planning.
- Not possible from there: anything needing an API key or MCP tool (job-search APIs, TinyFish, Composio, Miro), the Remotion editor, the Carousel pipeline, the full repo clones (the `repos/` snapshots still work).
- End the session by committing to a branch and pushing. Rahul merges. Never leave changes only inside a cloud session.
