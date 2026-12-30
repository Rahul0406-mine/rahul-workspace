# you need to self-host Github RIGHT NOW!!

- Category: content creation
- Creator: NetworkChuck
- Video: https://www.youtube.com/watch?v=jHnQycWHW-s
- Published: 2026-11-26
- Source: speech recognition or YouTube captions held in references/long-form/media. Condensed in our own words, not the full script.

## FIXED (only Rahul changes this section)

- "make sure you never remove important information, even if overlaping" (Rahul, Dec 25, 2026)

## Main point
You can run your own version of GitHub with Gitea, a free open source tool, on a cloud server or a machine at home. You then own your code, stay up when GitHub goes down, and can let AI agents (cloud or local) work on issues and open pull requests on your own server. If you still want a public copy, Gitea can mirror every push to GitHub.

## Hook and structure
- Opens with a command that repeats the title, "You need to self-host GitHub right now", followed at once by the payoff: "when GitHub goes down, you're still up."
- Builds trust before teaching: he has used Gitea for 6 months. Then he lists what you will be able to do by the end.
- Gives two reasons, then builds step by step: server, install, first push, agent access, mirroring, security. Each part ends with a visible win on screen.
- One silly zombie story from his earlier Git video runs through the demos. The agents' tasks become funny and easy to follow, and the local AI's horror ending is a payoff that he sets up, leaves running during the mirroring section, and returns to.
- Leaves his mistakes in (the bot lacks permission, a wrong path), which shows real fixes. Closes by asking viewers how their setup went and with a prayer.

## Condensed script
### 0:00 Why you need to self-host GitHub right now
- You can host what GitHub does on a server you control. Microsoft no longer controls your code.
- The tool is **Gitea**, a free open source alternative that he calls surprisingly easy to set up. He has used it for 6 months.
- **Reason 1:** you stop relying on GitHub. You own your code and do not have to wonder if GitHub is down, which he says happens kind of often.
- **Reason 2:** many people now code with AI but do not use anything like GitHub to organise and track their code. That is a mistake, because it gets messy once you build many features.
- This continues his recent video on Git, the open source technology behind both GitHub and Gitea. It shows how Git helps you and your agents keep track of what you build.
- He pictures an AI agent opening a pull request on a server you own. With local AI agents, everything stays local.
- **Where to host it:** somewhere reliable, and reachable by you and your agents. The same setup works in the cloud or at home. He uses a fresh Ubuntu machine and Docker. In theory Gitea works on anything that runs Docker.

### 2:26 Getting a Hostinger VPS (Sponsor)
- Sponsor: Hostinger, which rents cloud servers (a VPS is a virtual private server). He picks the KVM 2 plan and mentions a Black Friday deal and a coupon code.
- The same server could be your always-on coding hub, with Gitea plus Claude Code or Codex on it.
- **Setup:** choose Ubuntu 26.04, a location close to you and a root password. Copy the SSH command, run it in your terminal, accept the fingerprint, and enter the root password to check that you can log in.
- **Warning:** this server is on the internet and not locked down yet. That comes in a later step.

### 3:48 Installing Gitea with Docker
1. Install Docker and Docker Compose. He uses the official commands from Docker's website: first set up their APT repository, then one install command. All commands are in his guide.
2. Make a folder with `mkdir gitea` and `cd` into it.
3. Generate a database password with `openssl rand -hex 24` and copy it.
4. Create a hidden file with `nano .env` to store the settings:
   - `DB_PASSWORD=` the password you just made.
   - `GITEA_DOMAIN=` your address. On Hostinger, use the default DNS name shown under manage VPS. A custom domain works but is not covered. At home, use the server's IP address, for example 192.168.4.3.
   - `ACME_EMAIL=` your email address.
   - Save with Control X, Y, Enter.
5. Create `docker-compose.yml` with nano. Paste in the PostgreSQL version from Gitea's official site, since that is the database he uses. Leave it as it is.
6. Create `docker-compose.override.yml` and paste in his version. It overrides some options in the first file: the database password, your domain, and the ports.
7. Run `docker compose up -d`. It starts a few servers. The `-d` makes them run in the background.
8. Watch it with `docker compose logs -f server`. You can see it get a Let's Encrypt certificate for your site.
9. Open your address in a browser with `https` in front. On the first setup page most fields are already filled from your files. Check the website address and the custom SSH port, then change:
   - Only administrators can create accounts, so strangers cannot sign up.
   - Require sign in to view pages.
   - Add your administrator account.
   - Click install Gitea.

### 8:40 Pushing your code to your own Git server
- **Create a repo:** top right, new repository. He names it Git-Good. He does not make it private, because nobody can see it unless he invites them. It feels familiar if you know GitHub.
- His Git-Good project already exists on his computer and on GitHub. Now he wants it on Gitea too.
- **Get Gitea to trust your computer, using an SSH key:**
  1. If you have no key, run `ssh-keygen -t ed25519` and press Enter through the prompts.
  2. Print the public key with `cat ~/.ssh/id_ed25519.pub` and copy it. Use the `.pub` one.
  3. In Gitea: avatar, Settings, SSH and GPG keys, add a key, name it and paste it.
  4. Gitea also wants you to verify the key, in "a very strange way". Click verify and copy the command it gives. There are options for Windows PowerShell and CMD. Replace the filler with the path to your key, run the command, and paste the whole signature back.
  5. Test it with an SSH command to your own address on port **222**. A greeting with your username means it worked. Use your address, not his.
- **Connect the project:**
  1. Inside the project folder, `git log --oneline` shows your history and `git remote -v` shows where it currently points.
  2. Only if you already use GitHub: rename that remote from `origin` to `github`, so the name `origin` is free.
  3. Run `git remote add origin` plus the repo's address from Gitea. Switch the address from HTTPS to SSH before you copy it.
  4. Check with `git remote -v`.
  5. Run `git push -u origin main`. Refresh Gitea and the code is there.

### 13:31 Your AI agent works your issues (cloud and local)
- Agents reach Gitea through its MCP server (a connector that gives an AI tool access).
- **Give the agent an identity:**
  1. Profile, Site administration, Identity and access, User accounts, create an account.
  2. Set the user type to **bot**. He names it Leon.
  3. Generate a token for it and choose what it can access. He picks read and write on everything. Keep the token somewhere safe.
- **Install the MCP server:**
  1. From the Gitea MCP repo, open Releases, choose the latest stable one, and download the file for your system. He uses ARM64 for his Mac.
  2. Unzip it.
  3. Add it to your AI tool. For Claude Code: `claude mcp add`, the name gitea, `-e` with your Gitea host address, `-e` with the access token, then `--` and the path to the file. Other tools need a different command.
  4. Test it. He switched to Haiku, calling it "something real dumb", and asked how many issues were open. It worked and said the account was Leon.
- **Give it work through issues:** he says one of the best ways to give an agent work is a to-do list, and in both GitHub and Gitea that means issues.
  - He creates an issue called Zombie Story, asking for a hilarious moment in the zombie story file from the Git video. The story had stopped with him swinging his coffee cup like a bat.
  - **Prompt idea:** work issue number one, commit on a branch, and create a pull request.
  - The branch was pushed, but the agent could not open the pull request because Leon was not a **collaborator**. Fix: repo Settings, Collaborators, add the bot.
  - He then opened and merged the pull request on Gitea, much like on GitHub. The new line had Chuck asking the zombie "have you tried turning it off and on again?", and the zombie rebooted itself.
- **Local AI:** he makes a second task, a horrific twist ending (issue number three). You can launch a local model through Claude Code, and he uses Gemma 4 31B. Same instruction: work the issue on a new branch and create a pull request. It takes a while, so he moves on.

### 18:46 Mirroring Gitea to GitHub
- You may still want GitHub for public work: as part of your resume, or so others can download your open source project. Mirroring gives you both.
- **On GitHub:** Profile, Settings, Developer settings (at the very bottom), Personal access tokens. He makes a classic token with no expiration. A classic token cannot be limited to one repo, which he accepts.
- **On Gitea:** open the repo's Settings and scroll to Mirror settings.
  1. Under authorization, enter your GitHub username, with the token as the password.
  2. Tick sync when commits are pushed.
  3. Paste the GitHub repo's address, ending in `.git`, and click add push mirror.
  4. Click synchronize now. His GitHub repo then showed the latest zombie story.
- **Back to the local AI:** Gemma finished the issue in pull request number four. He is excited because it used no cloud AI, only his own hardware, apart from the Hostinger server that he runs himself.
- He merged it. In the new ending the zombie stands up and speaks in Chuck's own voice, the coffee turns to crimson sludge, Chuck's skin slides off like wax, and he turns out to be the glitch while the zombie is the only one alive. He calls it scary and pretty good.

### 21:33 Locking it all down
1. **Turn off password logins.** Right now anyone can try to connect on port 22 and guess the root password by brute force.
   - Copy your SSH key to the server. On Mac, use `ssh-copy-id` plus your server login, and enter the password one last time. Windows needs a different command, which is in his guide.
   - Log in again. It should not ask for a password.
   - Passwords still work at this point, so create a lockdown file on the server with three lines: password authentication off, interactive authentication off, and root login only with a key (`prohibit-password`).
   - Reload SSH, then test from another computer. His Windows PC was denied.
2. **Set firewall rules with UFW,** which is built into Ubuntu.
   - Rate limit port 22 over TCP, so people cannot hit it again and again.
   - Allow ports 80, 443 and 222 over TCP.
   - Enable UFW and check with `ufw status`.
3. **Add two-factor login to your Gitea account.** This protects the account, not the server.
   - Profile, Settings, Security, enroll in two-factor authentication. Scan the code with your app and enter the number.
   - Store the single use recovery key somewhere safe in case you lose your phone.
   - He signs out and in again to prove it works. You can also add a passkey.

### 24:20 Should you self-host your Git? (and a prayer)
- Other self-hosting options exist. He chose Gitea because he has used it for a long time, likes it and trusts it.
- He asks viewers to say in the comments how the setup goes and how free they feel, then ends with his usual prayer: your value does not come from your job.

## Doubtful words
- 1:50: the script says Hostinger "aren't the sponsor of this video". The chapter title says sponsor, so it is read as "are".
- 2:46: "2604" is read as Ubuntu 26.04, and "Code X" as Codex.
- 12:23: he says "git rename origin to GitHub". The step is described in words, because the full command is probably `git remote rename origin github`.
- 15:39: "Haku" is read as Haiku, which he names at 17:56.
- 16:37 to 23:41: "GitT", "Git T" and "get T" are read as Gitea.
- 18:03: the horror ending is issue number three, while the first was number one. The script does not say what number two was.
- 18:25: "Gemma 431B" is read as Gemma 4 31B.
- 22:26: the three lockdown lines are heard as "Password off, no. Interactive authentication, no. Permit root login, prohibit password." Copy the exact file from his guide.
- 23:15: "Support 80, 443, 222" is read as ports.
