# How Claude talks to ChatGPT (Orca browser)

## FIXED (only Rahul changes this section)
- "Have a chat with chatgpt" means the Orca browser at chatgpt.com, in the project "Workspace". (Rahul, Dec 22)
- The auditor gets the handoff and the one-line prompt, never a hint-laden prompt unless Rahul asks. (Rahul, Dec 22)
- Every conversation with ChatGPT is logged in the repo, one file per chat. (Approved by Rahul, Dec 22)

## Steps (Orca command line: `ORCA_CLI_COMMAND`, else `orca-ide`; never bare `orca` on Linux)
1. `tab list --json` to get the browser page id. Pin it.
2. Project page: `https://chatgpt.com/g/g-p-6af1e6e7119081918c4e9da8e31fbd90/project`. Sources tab: add `?tab=sources`. Project settings: Project actions, Project settings (Instructions are a collapsed section; Save closes the dialog). The field holds at most 8,000 characters: above that, Save stays disabled with no message. The live text is now about 7,800, so any addition needs a cut elsewhere. After Save, close and reopen the settings to confirm it persisted.
3. New audit chat: open the project page, `upload` the handoff to the "Add photos & files" button, `fill` the textbox with `Read this handoff and do what it says.`, then click Send. Fill again if Send stays disabled.
4. Same chat later (dispute or recheck): open the chat URL from `tab list`, fill, send.
5. Read the reply with `exec --command read`; cut at "Latest response". Check only the tail first: if it ends in "Thinking" or a status line, it is still working.
6. Wait time is 3 to 10 minutes for an audit. Poll at most every 2 minutes, in the background, never a foreground sleep over 100 seconds (the command times out).
7. Never paste ChatGPT's suggested text unchecked: check each before text against the file, apply, then log it.
8. After every exchange, save the chat: `bash scripts/save-chatgpt-chat.sh <chat-url> Work/meta/chatgpt/logs/YYYY-MM-DD-<topic>.md "<title>"`. Add a row to `Work/meta/chatgpt/logs/README.md` and commit both in the same pull request as the work. The script never overwrites: when a saved chat continues, save it again under a new topic name.

## Before sending
`bash scripts/pre-audit-check.sh <handoff>` passes, branch is pushed, Sources match `sources-expected.md`, handoff section 8 names the commit.
