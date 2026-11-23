---
name: install-repo
description: Install a GitHub repo and launch it on Rahul's machine without further instructions. Use when Rahul gives a GitHub repo and says "install this repo and launch it", "install and launch <url>", or "set up <repo> locally". Clones or downloads to ~/Work/<name>, starts it with Docker, tests localhost, and builds a one-word launcher command in ~/.local/bin that starts Docker, starts the app and opens the default browser.
---

# Install repo

Rahul gives a GitHub repo and says install and launch it. Do the whole recipe below without asking what to do. The pattern was set with openGym (`opengym`); the launcher template is `~/.local/bin/opengym`.

## Recipe

1. **Read first.** Fetch the README quick start, `docker-compose.yml` and `.env.example` (WebFetch the raw files). Use the repo's own steps, never a search summary.
2. **Get the code into `~/Work/<name>`.** `git clone` is blocked by the workspace guard ("git is Rahul's"). Use the tarball instead: `curl -sL https://codeload.github.com/<owner>/<repo>/tar.gz/refs/heads/<branch> | tar xz --strip-components=1`. Large repos download slowly (GitHub builds the archive on the fly); run it in the background and tell Rahul it is still going. Ask for the word "commit" or "push" only if he wants a real clone.
3. **Configure.** `cp .env.example .env`. Keep the port on localhost where the compose file allows it; say so if it binds to every interface.
4. **Launch.** `docker compose pull` then `docker compose up -d` (use `sudo docker` only if the docker group is missing). Check `docker compose ps` shows healthy, curl the port for HTTP 200, read the logs if it fails and fix it.
5. **Launcher.** Copy `~/.local/bin/opengym` to `~/.local/bin/<name>` with sed: replace the folder, the name, the port. It gives `<name>` (start Docker if down, `compose up -d`, wait for the port, `xdg-open` the URL), `<name> stop` and `<name> off`. `chmod +x`, `bash -n`, then test stop and start.
6. **Report in two lines:** the URL and the command. List one thing Rahul must do himself, if any (sign-ups, passkeys over HTTPS, API keys).
7. **Record.** Add the launcher to `.claude/tools/tools.yaml` and the chat's `state.yaml`. Records go under the records lock (CLAUDE.md step 7).

## Not Docker?

If the repo has no compose file, use its documented run command (npm, uv, cargo) in `~/Work/<name>`, keep it in a localhost-only mode, and make the launcher run that instead of compose. Never run `curl | sh` installers (tools.yaml setup rule).

## Rules

- Local only. Do not expose the app to the internet or open ports on the router.
- Never put real secrets in chat. Generate local ones into `.env`.
- Passwords, sign-ups and account creation on the app are Rahul's to do.
