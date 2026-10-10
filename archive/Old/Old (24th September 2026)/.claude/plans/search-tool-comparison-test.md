# Test: Native WebSearch vs Exa MCP vs ScrapeGraph MCP

## Context
Rahul pays for Exa and ScrapeGraph API keys (configured in `.mcp.json`) but doesn't know if they actually outperform Claude's built-in WebSearch tool — i.e. whether the spend is justified, and which tool to reach for in which situation. Discovered mid-planning: Exa and ScrapeGraph tools aren't currently registered in this session even though the config is correct (known issue, logged in `CLAUDE.md` — new/changed MCP servers require a Claude Code restart before their tools appear). Rahul is restarting now.

## Steps

1. **Verify tools are live post-restart**
   `ToolSearch` with `select:mcp__exa__web_search_exa,mcp__sgai__*` (or nearest exact names once visible) — confirm both servers actually registered before running the test. If still missing, fall back to the documented workaround (raw curl against the provider's REST API) rather than declaring it broken.

2. **Run one sample query through all 3 tools**
   Query: business-relevant — something like *"What are marketing agencies currently paying for AI automation/workflow tools, and what objections come up in buyer conversations?"* (final wording can flex slightly to fit each tool's query style, same intent).
   - Native `WebSearch`
   - Exa MCP search tool
   - ScrapeGraph (`sgai`) MCP search tool

3. **Compare results on fixed criteria**
   For each tool's output, evaluate:
   - Relevance to the actual question (not just keyword match)
   - Source quality/credibility and recency
   - Depth (snippet-only vs full content vs synthesized answer)
   - Number/diversity of sources returned
   - Speed (rough, qualitative)
   - Anything hallucinated or unsupported

4. **Deliver a verdict**
   A short comparison table + written recommendation: which tool to default to for which case (e.g. quick fact-check vs deep competitor research vs scraping a specific page), and whether the Exa/ScrapeGraph spend is earning its keep given native WebSearch is free.

## Notes
- No files change as part of this — it's a live tool test, output goes to chat.
- If ScrapeGraph's tool is built for structured scraping rather than open-ended search, note that distinction rather than forcing an apples-to-apples score.
