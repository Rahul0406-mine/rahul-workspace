# you need to learn Git RIGHT NOW!!

- Category: content creation
- Creator: NetworkChuck
- Video: https://www.youtube.com/watch?v=c5TSRxrDEK8
- Published: 2026-11-18
- Source: speech recognition or YouTube captions held in references/long-form/media. Condensed in our own words, not the full script.

## FIXED (only Rahul changes this section)

- "make sure you never remove important information, even if overlaping" (Rahul, Dec 25, 2026)

## Main point
Git is a save system for code, and for anything else you keep in files. It lets you track every change, go back in time and try risky ideas safely. NetworkChuck says you need it now because AI agents write so much of your code, and knowing Git means your agent cannot "pull anything over on you".

## Hook and structure
- Opens with a command, "You need to learn Git right now", then ties an old tool to a current worry: you or your AI will break the code. The promise follows at once: by the end you will know Git better than your agent.
- One familiar comparison carries each hard idea. A commit is a game save, staging is a stamped envelope, HEAD is the "you are here" mark on a mall map, checkout is the DeLorean, main is the "sacred timeline" and a conflict is a "timeline crime".
- It is a follow-along build on one tiny project. Each new command answers a small problem he has just created, and he leaves his own errors in.
- Attention is held with running jokes (Git puns, coffee breaks between sections, a silly zombie story that keeps growing) and teases such as "Don't look at that yet".
- Closes by showing that even a merged mistake can be undone, teases part two and ends with a prayer.

## Condensed script
### 0:00 Why you need Git right now (and why Git is not GitHub)
- Git is the game save feature for all the code you put out with AI. You can keep track of what you are doing and which features you add, and go back to fix what you or your AI will inevitably break.
- It is not only for code. He uses it to track everything, "from my harness to my health".
- Git is not GitHub. Git is its own open source technology, and it is what powers GitHub. The two work together.
- **Origin:** Linus Torvalds, the Linux creator, made it, essentially as a save feature for code.
- **Comparison:** in Resident Evil Requiem he saves on the typewriter just before a scary area. Git does that for your agent's code, and for your life.
- You are meant to type along, not just watch.

### 1:15 How CodeRabbit reviews your AI's pull requests (Sponsor)
- Sponsor: CodeRabbit, an AI tool that reviews and explains pull requests inside GitHub.
- The teaching point inside the ad: a pull request is the moment you ask to add a batch of code to the main app. He says AI now writes these nine times out of ten, but whoever clicks merge in production is responsible.

### 3:01 Installing Git and building a tiny repo to track
1. Check whether Git is there with `git --version`. It comes installed on most systems and can be installed anywhere. If it is missing, use the install commands he shows on screen.
2. Make a project folder and go into it: `mkdir git-good` (?), then `cd git-good`.
3. Create two files. What you write in them does not matter much.
   - `nano index.html`, a basic website with the line "hey, it's a website".
   - `nano zombiestory.md` (?), with the line "hey, it's a zombie story".
   - Save in nano with Control X, then Y, then Enter. `ls` shows both files.
4. Set three global settings:
   - `git config --global user.name "Your Name"`
   - `git config --global user.email "your email"`
   - `git config --global init.defaultBranch main`
   - The name and email tell Git who is making each change, like signing your name.
5. Run `git init` to turn the folder into a Git repository, or repo.
   - Git says the repo is empty, because the files are not tracked yet.
   - `ls -la` shows a new hidden folder, `.git`. Everything Git does is kept in there.

### 5:01 git status, staging with git add, and your first commit
- `git status` gives you your bearings. Here it shows three things: you are on branch main, there are no commits yet, and both files are untracked. They exist only in the local folder and are not part of Git yet.
- `git add index.html` adds one file. `git add .` adds everything in the directory.
- Added files sit in a staging area, a kind of limbo. **Comparison:** the letter is written, in its envelope and stamped, but not yet in the mailbox.
- A second `git status` shows the two new files in green, ready to be committed.
- `git commit -m "my first commit"` puts the letter in the mailbox. The `-m` adds a message saying what you did. The files are now part of the repo, and Git reports two files changed and two insertions.
- `git log` lists the author, date and message of each commit. `git log --oneline` gives a simpler view.
- To see Git in action, he edits both files: each gains some text and loses a comma.

### 7:28 Seeing exactly what changed with git diff
- `git diff` shows exactly what changed in each file: the removed comma, an added space and the new line of text.
- These changes are tracked but not official. They live only in the local files until you stage and commit them.
- After `git add .`, plain `git diff` shows nothing, because the changes have moved to staging. Use `git diff --staged` to see them there.
- He commits with the message "our first change". `git log --oneline` now shows two commits, which are two save points in the game.
- **HEAD** is the "you are here" mark on a mall map. It tells you which commit you are on.
- The hash beside each commit identifies it. You use it later.

### 9:03 Breaking your code and fixing it with git restore
- He deletes the "it was dark" line from the story and saves, so the story is broken.
- `git restore zombiestory.md` brings the file back from the last save point.
- For practice he adds "I hate this change" to both files, stages them and commits with that same message. There are now three commits.

### 9:53 Time travel to an old commit with git checkout
- To see how things were at the first commit, copy its hash from the log and run `git checkout <hash>`. He compares it to checking a book out of a library.
- HEAD now points at the first commit. The log shows only that one commit, because you are back in time.
- `git switch main` returns you to the present. Main is the name of the main branch.
- All of this history is held in the files and folders inside `.git`.

### 11:07 Git branches: an alternate timeline off the sacred timeline
- Main is the "sacred timeline". A branch is an alternate timeline split off it, a safe place to break and change things without touching main. Main is itself a branch.
- **Why use one:** you want to try something wild, or let an agent or another coder experiment, while every commit on main stays the way you want it.
1. `git branch` lists the branches. The asterisk marks the one you are on.
2. `git branch zombie-attack` (?) creates a branch.
3. `git switch zombie-attack` moves you to it. It starts as an exact copy, with the same files and commits, and the log shows both branches on the same commit.
4. He removes "I hate this change" from the story, adds a new story beat, checks `git diff`, stages, and commits as "new story beat".
5. The log now shows this branch one commit ahead of main.
6. After `git switch main`, the story is as it was before and the new commit is not in the log. Switching back brings it all back.
- The point of a branch is to make changes and, if they are good, bring them into the main code. That is called merging.
- To merge, first go to the branch that should receive the changes with `git switch main`, then run `git merge zombie-attack`.

### 14:05 Merging a branch back into main
- Git calls this merge a "fast forward". Main was simply behind the other branch, so it moved ahead to the later commit. Both branches now sit on the same commit.
- He says your agent does this a lot when you ask it to code.
- The merged branch has no more use, so delete it with `git branch -d zombie-attack`.

### 15:13 Putting your repo on GitHub with the GitHub CLI
- Everything so far, history included, has lived in one folder on your computer. A remote is for backing up, sharing or showing off your work, and inviting others to code with you.
- GitHub is by far the most famous remote, but not the only one. GitLab and Bitbucket are also cloud-based. You can self-host too, which is his favourite and the subject of another video. He uses GitHub here because everyone knows it and it is a good place to learn.
1. Install the GitHub CLI, the tool that runs GitHub from the terminal. Check it with `gh --version`.
2. Make a free GitHub account if you do not have one.
3. Run `gh auth login`. Choose github.com, then HTTPS, then log in with a web browser. Open the page and enter the one-time code from the terminal.
4. Run `gh repo create git-good --private` to make an empty remote repo. The `--private` switch keeps it private even though GitHub is a public site. The command also prints the repo's web address.

### 17:19 Keeping secrets off GitHub with .gitignore
- **Warning:** a repo can hold things that should not go public. His example is a `.env` file with passwords or secret keys that your code uses.
- Before you upload anything, create a file with `nano .gitignore` and list the names to leave out, here `.env`. Those files will not be uploaded.
- Next, tell the local repo that it has a remote place, "a vacation home in Cabo", using `git remote add`.

### 18:17 git remote and git push: sending your code up
1. `git remote add origin <repo URL>`. Origin is the name for the remote place. The URL must end in `.git`.
2. `git remote -v` shows your current remotes.
3. `git push -u origin main` sends the main branch to origin.
- **His error:** Git asked for a username although he was already logged in. Running `gh auth setup-git` fixed it. You may not hit this.
- After a refresh, GitHub shows the files and all four commits.

### 19:34 git clone and git pull: a second copy of your repo
- `git clone <repo URL>` downloads the whole repo with its full history. The name clashed with his existing folder, so he made a new directory, `test-git-good` (?), and cloned inside it.
- **Push a change:** back in the original folder (`cd ~/git-good`) he adds a line where Chuck pulls a cup of coffee out of his beard. He checks, adds and commits it. The remote knows nothing about it until `git push`.
- The earlier `-u` is why plain `git push` now works, without naming origin and the branch.
- `.env` does not appear on GitHub, because it is listed in `.gitignore`.
- **Pull a change:** he edits the story on the GitHub site, so the coffee gives zombie fighting powers, and commits straight to main. In the terminal, `git pull` brings that change down.
- The log now shows where the local main and the remote (origin) main each are.
- Your agent usually handles much of this for you.
- GitHub also has a built-in to-do list for handing features and problems to agents or people in an organised way.

### 22:06 Handing GitHub issues to an AI agent
- Issues are a feature of GitHub and most other remote services, not of Git. Traditionally they are a to-do list for coders: add this, fix that. On an open source project you might open one to report a broken button.
- **Create one:** `gh issue create --title "add a line" --body "..."`. The body tells the worker what to do, here one more line for the scary story in the named file. `gh issue list` shows it as number one.
- **Second issue:** titled "Japanese", it asks for the story translated into Japanese in another file.
  - `--label` adds a tag such as feature or bug. His command failed because that label did not exist in the repo, so he created the issue without one.
  - `--assignee` gives the issue to a person or an agent such as Claude, which he says can then work it automatically. He skips it.
- **Give it to the agent:** he treats the cloned folder as the agent's separate computer. He runs `git pull` to be up to date, starts the agent there and says: work issue number one, and do it in a branch.
  - The agent has the same directory, GitHub CLI and Git, so it reads the issue, creates a branch and adds a line where NetworkChuck swings his coffee cup like a bat.
  - He forgot to ask for a push, so he tells it to push. The branch then shows on GitHub, where you can switch branches from a menu.
- **Look at the work from your own folder:**
  1. `git branch` does not show the agent's branch yet.
  2. `git fetch` grabs the branch, like a dog fetching. Nothing is merged.
  3. `git branch -a` lists all branches, including remote ones. Plain `git branch` still hides it.
  4. `git switch <branch name>` moves you there. Printing the story with `cat` shows the new line.
  5. The log shows this branch matching the remote one and ahead of everything else.

### 27:05 Pull requests: merging your agent's branch the GitHub way
- A pull request asks permission to merge a branch into main. It belongs to remote services such as GitHub, Gitea and GitLab, not to Git. GitLab calls it a merge request, which describes it well.
- He goes back to the agent's folder, resumes the conversation and tells the agent to create a pull request. It uses `gh pr create` with more options than you might add yourself. The result is number three, and he is not sure why it got that number.
- `gh pr view 3` shows the details: it adds one line and closes issue number one.
- **The usual flow now:** start with an issue, create a branch, work the issue, then open a pull request asking to add the fix to main.
- `gh pr checkout 3`, run in your own repo, does the same job as fetching and switching. It puts you in that version of the code so you can check it.
- **Merge on the web:** open the pull request, click merge, confirm, then delete the branch, which is now safe to remove. Your local copy is still old until you run `git pull` on main.
- **Second round in the terminal:** he tells the agent to work issue two on a branch and create a pull request.
  1. `gh pr checkout 4` to review the Japanese story.
  2. `git switch main`.
  3. `gh pr merge 4 --merge`. The merge happens on the remote, so the file is not in the local folder yet.
  4. `git pull` brings it down.

### 31:01 Committing a timeline crime (a merge conflict on purpose)
- Conflicts do happen, so he makes one on purpose.
1. In the agent's folder he pulls the latest version and creates an issue to change the zombie website.
2. The agent works issue five on a new branch and opens pull request six.
3. Meanwhile, in his own folder, he adds "the best zombie website ever" to the same website file, commits it and pushes to main.
4. He fetches the agent's branch, opens the page and likes the design.
5. Back on main, he tries `gh pr merge 6 --merge`.

### 32:37 Fixing a merge conflict and merging the pull request
- The merge is refused as not mergeable.
- **Why:** the agent branched from main as it was. While it worked, he committed a change to main. The agent's branch fits the old main, but the new main is a commit ahead, with changes the agent does not know about.
- **Fix it on GitHub:**
  1. Open the pull request. It says the branch has conflicts that must be resolved.
  2. Click resolve conflicts. The editor shows both versions: the agent's website as the current change, and his one line from main as the incoming change.
  3. Choose the current change, the incoming change or both. He first keeps only the agent's website, then starts again and accepts both, so his line sits at the bottom.
  4. Mark it as resolved and commit the merge.
  5. Merge the pull request and confirm.
- Run `git pull` at home. The log now ends at the merge of pull request six.

### 34:36 Undoing a merged pull request with revert
- You can undo a merge you hate.
  1. In GitHub's pull requests, change the filter to show closed ones and open the merged one.
  2. Click revert. This makes a new pull request that reverses the changes.
  3. Merge that one, then run `git pull`. The website is basic again.
- Part two will not rely on GitHub, which he says "always goes down". He will self-host with Gitea, which his own organisation uses.

### 35:34 A prayer for you
- Outro: he prays for viewers, their work, families and struggles. He adds that foundational skills like Git still matter in the age of AI, despite the temptation of shortcuts, and that Git makes your projects better.

## Doubtful words
- 1:16 to 1:57: the captions say "Codecademy" several times. The chapter title and the later captions say Code Rabbit, so CodeRabbit is used.
- 3:01 onwards: the folder is heard as "git good", and once written "git-good" at 28:44. The exact spelling on screen is not certain. The same goes for "test git good" (19:40), later heard as "test it good".
- 3:25: the story file is heard as "zombie story dot md" and written "zombiestory.md" at 22:33. It could contain a hyphen.
- 3:49 and 5:53: he says to put the name and the commit message "in between parentheses". Quotation marks are used here, as the commands need them.
- 7:59: the captions say "git diff dash dash stage dot". Read as `git diff --staged`.
- 11:49: the branch is heard as "zombie attack". The hyphen is an assumption, since a branch name cannot hold a space.
- 27:06 and 34:59: the captions say "Git T". Read as Gitea, the self-hosted Git service.
