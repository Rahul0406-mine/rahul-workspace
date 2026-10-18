# Labels to check

Each prompt has a label: the cheapest model that does the task well, and which workspace docs Jev must give Claude. Claude wrote these labels. Overrule any by replying with the id and the right label, for example "h090 sonnet" or "h154 docs job-hunt". Anything you do not mention stays as it is.

Model guide: haiku = one fact or one-word reply; sonnet = bounded task with a clear shape; opus = design, plans, flaw hunting, judging people, research across many sources.

## Held-out set (40 prompts, scored once at the end)

| Id | Prompt | Model | Docs it needs | Docs fine either way |
|---|---|---|---|---|
| h016 | can you actually store the entire transcript also so that i can give to chatgpt | sonnet | none |  |
| h019 | now actually tell me what things we have left off on jev?   What i had in mind was building the jev frontman for our workspace and then usin... | opus | none | tools |
| h024 | why is the challeng hook not working? | sonnet | none | tools |
| h030 | in the desk mod, i am seeing a window "workspace records" so what it actually means? | sonnet | none |  |
| h031 | SO WHAT IS AUTO MODE SETUP? | haiku | none | tools |
| h033 | well i have closed those sessions, so help me find that session and you wrap it, then now that you found these edge cases, fix our hooks so ... | opus | none |  |
| h038 | well on other hand, i need the status line back, just undo everything we did in this session | sonnet | none | git |
| h041 | Can you review and the tell me what flaws are there if we go through with the codex version and with the browser/chat versions the advantage... | opus | none | tools |
| h042 | Can you actually tell if there is anyone out there who have figured out a way and built a bridge btw claude and chatgpt where claude can wor... | sonnet | none | tools |
| h044 | Can you also tell me like if we are storing history like, are we leaving fingerprint on things that we are deleting, we considered and teste... | sonnet | none | git |
| h053 | Now I have installed handy. Can you actually tell me what all stuff I need to change or update within handy so that I would be very helpful ... | sonnet | tools |  |
| h059 | lets remove aws cli and all the skills related to that cause i cant access the credits from aws to use the llm models, so i plan to omit the... | sonnet | tools |  |
| h064 | yes delete it, and delete every other folder in building which we have placed, | sonnet | none |  |
| h065 | then so the handoff.md is like a template? | haiku | none |  |
| h068 | now lets continue the work | sonnet | none | job-hunt, content-creation |
| h070 | so what is happening | haiku | none |  |
| h081 | DELL@DESKTOP-TESEMC5 MINGW64 /e/Workspace (main) $ curl -fsSL https://composio.dev/install / sh curl: (28) Failed to connect to composio.dev... | sonnet | tools |  |
| h083 | does composio have any cli? | haiku | tools |  |
| h085 | 1. Founding GTM, Head of GTM, GTM engineer thats it  2. yes  3. we can actually see throught the paperclip ideas too. Now tell me what you t... | sonnet | job-hunt |  |
| h097 | are we saving the plans that are approved, if yes then where | haiku | none |  |
| h104 | dont say sorry but tell me exactly why you did it wrong | sonnet | none |  |
| h113 | Now amoge the models you have picked consider the price, why have you recommended astra when we have luna or tera models which are cheaper | sonnet | tools |  |
| h118 | So I want you to give me a table about the benchmark details and the to and the cost for API keys for the following models. I want to know t... | sonnet | tools |  |
| h130 | https://github.com/paperclipai/paperclip.git I want your review on this repo and tell me if we will use this or not, and also suggest what w... | opus | none | tools, job-hunt |
| h139 | help me install this repo https://github.com/teng-lin/notebooklm-py.git, i have followed the steps and once check if it is working or not. I... | sonnet | tools |  |
| h146 | so we have placed gates and so much for the last 2 days, so what happend with all those stuff | sonnet | none |  |
| h154 | i want to know why you have opted suprava sabat, if you dont know search online | sonnet | human-truth | job-hunt, content-creation |
| h157 | lets then fire the creators search in GTM field, we have already planned this, so i guess you can find the plan and what we have to do, Now ... | sonnet | content-creation | job-hunt, human-truth |
| h158 | Lets actually fire the jobs search pipeline now, help me find what all jobs are posted in the past 3 days. Now read through the pipeline and... | sonnet | job-hunt |  |
| h164 | fix it, ok, actually i think https://github.com/Panniantong/Agent-Reach this will be very helpful because this will be helpful and my accoun... | sonnet | tools |  |
| h177 | judge them and then tell me what you think, as for the company stack with all those companies, they are company founders and ceos not from g... | opus | content-creation, human-truth |  |
| h191 | So another thing that I would also say that uh, case two will be turning that research and uh, everything that we put it and built into a ca... | opus | content-creation | job-hunt |
| h192 | So after we pull the job postings, here is the idea that I have on in mind on where those job postings will end up. So first case is I will ... | opus | job-hunt |  |
| h194 | read the complete repo of jev-by-typesafe along with jev ultrafast | sonnet | none | tools |
| h207 | place them, increase the x and linekdin limits to 100 times a day | sonnet | none | job-hunt, tools |
| h236 | yes they should come out and should not run automatically, now push the present workpace to the git and /wrap | sonnet | git |  |
| h253 | right now i have tried to use claude login command in my terminal and now the link is opened in microsoft edge | sonnet | tools |  |
| h283 | i have seen my usage and it showed that 82% of my tokens were at >150k context so what that means | sonnet | none |  |
| h312 | So right now we will actually do something that we were planning and that is to restructure the workspace and place proper gates and harness... | opus | none |  |
| h313 | so when i am trying to open the claude sessions, i am seeing this message, connection refused - a firewall or proxy may be blocking it (ECON... | sonnet | tools |  |

## Original set (24 prompts from the first test)

| Id | Prompt | Model | Docs it needs | Docs fine either way |
|---|---|---|---|---|
| p01 | what is 2+2? answer with the number only | haiku | none |  |
| p02 | so is the work completed? | haiku | none |  |
| p03 | hey now can you see if you have access to aws cli | haiku | tools |  |
| p04 | place them, archive it, ok | sonnet | none |  |
| p05 | check for the placement file if not, then place it where it must be | sonnet | none |  |
| p06 | Now what is the next thing we need to start, is there anything we have left off | sonnet | none | job-hunt, content-creation |
| p07 | Dont focus on the pay, focus only on the role | sonnet | job-hunt |  |
| p08 | Install the Composio CLI: curl -fsSL https://composio.dev/install / sh, then run composio login. | sonnet | tools |  |
| p09 | can you check if notebooklm is installed in anyother drives or folders which is why it is not working properly | sonnet | tools |  |
| p10 | but right now when i am giving any commands in my terminal like login and stuff, copilot is opening why chrome is not opening | sonnet | tools |  |
| p11 | https://github.com/diegosouzapw/OmniRoute.git Is this worht to use? | sonnet | none | tools |
| p12 | only rate the latest 7 repos, give me a table wth detailed thoughts | sonnet | none | job-hunt |
| p13 | Now create a diagram using the skill we have installed for the job pipeline that you have built | sonnet | job-hunt |  |
| p14 | Now actually give me a summary so that i can update the chatgpts memeory so it knows exactly what we are doing so it will do a better job | sonnet | none | job-hunt, content-creation, tools |
| p15 | approved, use browser tool, GTM based on saas and B2B there might be difference so think through them also | opus | job-hunt | tools |
| p16 | i actually have a setup in mind, where if a session is idle for 55 minutes, a script must run which will enable the wrap up hook automatical... | opus | none | tools |
| p17 | and there is also another thing to address right now I think we have two hooks that actually do the same thing first we have this save sessi... | opus | none |  |
| p18 | Okay, so I actually want to understand what is the difference between how to work and hard rules that you have written in the Claude MD file... | opus | none |  |
| p19 | now then tell me which models to pick, for the council, we will use the open ai and grok models from bedrock. Now think properly and then te... | opus | tools |  |
| p20 | commit the changes in Building and push to GitHub | sonnet | git | tools |
| p21 | draft a LinkedIn post about how I built the job radar | sonnet | content-creation | job-hunt |
| p22 | what would a hiring manager at a seed stage startup want to see in a GTM Engineer portfolio | opus | job-hunt, human-truth | content-creation |
| p23 | I'm on my phone without the laptop, can you check HANDOFF and tell me what's next | sonnet | cloud-sessions |  |
| p24 | write a cold message to a recruiter at Clay for a GTM Engineer role | sonnet | job-hunt | human-truth, content-creation |
