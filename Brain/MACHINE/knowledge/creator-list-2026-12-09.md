# Creator list: GTM and founder audience, LinkedIn, X and Substack (2026-12-09)

Merges the earlier GTM lists with creators found in the X and Substack library and the Taplio logs. Data: `Work/content-creation/creators/creators.jsonl` (rebuild with `build.py`). Chat `.machine/chats/2026-12-09-creator-list-merge/`, plan `plan-creator-list-merge.md`, task PARK-219.

## 1. Conclusions

- 532 creators in total: 82 only from the earlier lists, 17 in both, 433 found only in the logs. Platform tags overlap (one creator can sit on several): substack 196, x 185, linkedin 147, web 8, podcast 5, github 4, youtube 2, beehiiv 1, medium 1.
- The earlier lists serve the job hunt (follow GTM engineers). The logs serve the founder audience work (who writes about the four segments' pains) and format study. The two groups barely overlap: only 17 creators appear in both, so the hunt list and the founder-audience list are separate lists.
- Creators matched to a segment by a search that surfaced them: losing clients 81, cannot take more clients 79, selling stops 55, new buyers 49. A match means a search for that pain returned them, not that they are the best voice on it.
- Reach numbers exist only for X Articles (views, bookmarks), LinkedIn posts (likes, followers) and the 149 top Substack publications. Substack creators found by segment search have a link and a title but no reach number yet (an open gap, section 6).
- No creator in this list is verified beyond the listing. Evidence tier for log rows: observed (the number was on a platform page on 2026-12-09, nothing checked outside it). Earlier rows keep their tiers: self claim, cited or inference.

## 2. How creators were selected

Tests fixed before the counts were read. Earlier creators are kept whatever the numbers say. New creators from the logs enter only if they pass the test for their platform; the number that passed is whatever it was.

| Platform | Test | Examined | Passed (new or merged) |
|---|---|---|---|
| LinkedIn (Taplio logs) | One logged post with 1,000 or more likes, or two or more posts with 100 or more likes | 511 authors | 125 new, 10 merged into earlier creators |
| X (Articles) | One Article with 1,000,000 or more views, or an Article with 100,000 or more views that a segment search returned | 612 authors | 149 new, 10 merged into earlier creators (2 of those, Fivos Aresti and Dan Rosenthal, are below the test and kept as earlier creators) |
| Substack top posts | Two or more of the logged top posts with 500 or more likes | 149 publications | 44 new, 2 merged |
| Substack segment search | Any publication a segment search returned (no reach test possible) | 118 publications | 118 new |

## 3. Founder audience, by segment

Creators whose content a segment search returned. Sorted by the reach number where one exists.

### Losing clients about as fast as winning them (81)

| Id | Creator | Platform | Reach number | Best item | Evidence |
|---|---|---|---|---|---|
| C277 | Anatoli Kopadze (@AnatoliKopadze) | x | 24.4M views, 34k bookmarks | [Loops explained: Claude, GPT, Mira and what actually works](https://x.com/AnatoliKopadze/status/2068328135611822149) | observed |
| C269 | Superior (@andreysuperior) | x | 13.1M views, 15k bookmarks | [There Are Only 4 Ways to Make Money. Everything Else Is a Story.](https://x.com/andreysuperior/status/2087519404976156987) | observed |
| C234 | Nav Toor (@heynavtoor) | x | 12.2M views, 84k bookmarks | [How to set up Claude Cowork the right way(so it actually does your wor](https://x.com/heynavtoor/status/2026717574776631556) | observed |
| C318 | Achilles (@achillesx) | x | 6.2M views, 41k bookmarks | [How to become dangerously attractive in 60 days](https://x.com/achillesx/status/2012900090420040160) | observed |
| C242 | Corey Ganim (@coreyganim) | x | 5.3M views, 31k bookmarks | [Claude Cowork Masterclass for Beginners (full tutorial)](https://x.com/coreyganim/status/2028470330247803361) | observed |
| C283 | AI Edge (@aiedge_) | x | 4.1M views, 20k bookmarks | [The Ultimate Beginner’s Guide to Claude (March 2026) ](https://x.com/aiedge_/status/2029233676111008061) | observed |
| C240 | Khairallah AL-Awady (@eng_khairallah1) | x | 4.0M views, 11k bookmarks | [How to Build & Sell AI Automations That Generate $10K Per Month (Full ](https://x.com/eng_khairallah1/status/2050505874125529592) | observed |
| C260 | Idea Browser (@ideabrowser) | x | 2.4M views, 16k bookmarks | [How to make $1M in 2026 using Claude Memory (step by step business pla](https://x.com/ideabrowser/status/2028111088449896826) | observed |
| C259 | giyu_codes (@giyu_codes) | x | 954k views, 11k bookmarks | [How I got a job in tech in 30 days. Zero experience -> First job. ](https://x.com/giyu_codes/status/1855657905611260216) | observed |
| C005 | Alex Vacca (@itsalexvacca) | linkedin/x | 871k views, 6,275 bookmarks | [How to Build Services-as-Software Business ](https://x.com/itsalexvacca/status/2044502868556992937) | observed |
| C255 | CyrilXBT (@cyrilXBT) | x | 849k views, 6,425 bookmarks | [How to Become a Claude Architect in 6 Months (Full course)](https://x.com/cyrilXBT/status/2034634956643737701) | observed |
| C226 | Logan Gott (@LoganTGott) | x | 727k views, 5,077 bookmarks | [How to BEAT the new LinkedIn algorithm in 10 steps ](https://x.com/LoganTGott/status/2040465091225645231) | observed |
| C351 | Zack Shapiro (@zackbshapiro) | x | 709k views, 2,880 bookmarks | [The 10x Lawyer ](https://x.com/zackbshapiro/status/2031717962948690355) | observed |
| C343 | YanXbt (@Yan_xbt) | x | 708k views, 1,764 bookmarks | [15 LEVELS OF HERMES AGENT. FROM CHATBOT TO 24/7 AUTONOMOUS SYSTEM.](https://x.com/Yan_xbt/status/2068629714776756339) | observed |
| C270 | Amin (@eCom_Amin) | x | 666k views, 7,703 bookmarks | [how to print $1M in 2026 by targeting 60yo millionaires with bing ads](https://x.com/eCom_Amin/status/2018396820288819232) | observed |
| C358 | Kanika (@KanikaBK) | x | 582k views, 1,455 bookmarks | [Loop Engineering: 10 Ways I went from an average Prompter to System Bu](https://x.com/KanikaBK/status/2080540888485544439) | observed |
| C350 | kiosa (@thegreatest_sv) | x | 522k views, 810 bookmarks | [I built a website with Claude in one afternoon and sold it for $10,000](https://x.com/thegreatest_sv/status/2062248524486492308) | observed |
| C298 | damien (@damienghader) | x | 389k views, 1,892 bookmarks | [The Complete Guide: Lovable Slide Decks & Proposals](https://x.com/damienghader/status/2023780178128728201) | observed |
| C366 | Vitto Rivabella (@VittoStack) | x | 374k views, 2,674 bookmarks | [A Security-First Guide to Running OpenClaw (in 9 Steps)](https://x.com/VittoStack/status/2018326025373900881) | observed |
| C004 | Michel Lieben (@MichLieben) | linkedin/x | 364k views, 2,878 bookmarks | [The GTM Flywheel Behind $7M ARR (And Why We Killed Our Outbound Engine](https://x.com/MichLieben/status/2032479501842801080) | observed |
| C228 | paolo trivellato (@paolo_scales) | x | 341k views, 3,173 bookmarks | [the psychology behind viral linkedin content ](https://x.com/paolo_scales/status/2035437083175592061) | observed |
| C369 | Hytale (@Hytale) | x | 318k views, 170 bookmarks | [Hytale Patch Notes - Update 3](https://x.com/Hytale/status/2023787591863058766) | observed |
| C224 | George Clements (@georgeclem) | x | 315k views, 1,356 bookmarks | [How I Set Up a New Meta Ads Campaign for My Agency in 2026 (step-by-st](https://x.com/georgeclem/status/2053250110545334519) | observed |
| C222 | EP (@eptwts) | x | 311k views, 3,645 bookmarks | [distribution 101: how to sell your products](https://x.com/eptwts/status/2082083321383997553) | observed |
| C230 | Dimitar Angelov (@dimitarangg) | x | 292k views, 3,025 bookmarks | [how to book 60+ calls/mo by automating cold outreach with clawdbot (x ](https://x.com/dimitarangg/status/2022410074593939657) | observed |
| C354 | Soleio (@soleio) | x | 271k views, 1,009 bookmarks | [How You Source Great Designers](https://x.com/soleio/status/2032284102322495604) | observed |
| C370 | MILO (@Nero) | x | 270k views, 194 bookmarks | [Meet the Klepto Queens of the British Far-Right](https://x.com/Nero/status/1825811577926476282) | observed |
| C237 | Zephyr (@Zephyr_hg) | x | 226k views, 1,258 bookmarks | [The $47K/Month AI Business Hidden Inside Every Local Service Industry ](https://x.com/Zephyr_hg/status/2047943453175120151) | observed |
| C328 | X Academy  (@joinxacademy) | x | 219k views, 1,787 bookmarks | [Everyone should build a High-Profit One-Person Empire™ ](https://x.com/joinxacademy/status/2070855856959209986) | observed |
| C353 | zostaff (@zostaff) | x | 217k views, 264 bookmarks | [Loop Engineering: Four Loops That Actually Works](https://x.com/zostaff/status/2070852153594290195) | observed |
| C233 | Mark Vassilevskiy (@MarkKnd) | x | 194k views, 2,643 bookmarks | [The easiest path to get to 30k followers on X](https://x.com/MarkKnd/status/2023413937719672979) | observed |
| C349 | felix (@felixplugs) | x | 189k views, 394 bookmarks | [Why Clipping Platforms Are a Huge Scam...](https://x.com/felixplugs/status/2078417589605445697) | observed |
| C223 | Luke Pierce (@lukepierceops) | x | 188k views, 2,513 bookmarks | [How to Build a $20k/mo AI Agency in 2027 (Full Guide)](https://x.com/lukepierceops/status/2128603032682217738) | observed |
| C317 | Ihtesham Ali (@ihteshamali) | x | 161k views, 1,798 bookmarks | [The 10 OpenClaw Agents That Are Actually Printing Money in 2026 (and h](https://x.com/ihteshamali/status/2021254917474980157) | observed |
| C352 | Prajwal Tomar (@PrajwalTomar_) | x | 159k views, 509 bookmarks | [These 10 Skills Turn Claude Code Into an ENTIRE Team.](https://x.com/PrajwalTomar_/status/2074095215422705805) | observed |
| C299 | Arman Hezarkhani (@ArmanHezarkhani) | x | 148k views, 1,639 bookmarks | [The Ultimate Guide: How to Automate 90% of Your Job with AI (Without G](https://x.com/ArmanHezarkhani/status/2025589452274282923) | observed |
| C355 | Robin Delta (@heyrobinai) | x | 145k views, 2,064 bookmarks | [5 ways to make money with OpenClaw (real examples)](https://x.com/heyrobinai/status/2023013279778353205) | observed |
| C236 | Clifton Sellers (@CliftonSellers) | x | 131k views, 811 bookmarks | [You’ll never be Dan Koe. Stop Trying.](https://x.com/CliftonSellers/status/2012509424456171710) | observed |
| C367 | Robert Allen (@SatoshiSound) | x | 131k views, 160 bookmarks | [The Benevolent King](https://x.com/SatoshiSound/status/2073487446600298941) | observed |
| C232 | zack (@whotfiszackk) | x | 128k views, 2,961 bookmarks | [reddit + claude + $30 info product = multi 6-figs ](https://x.com/whotfiszackk/status/2009506148781838443) | observed |
| C258 | Pascio (@IAmPascio) | x | 120k views, 1,550 bookmarks | [How to become internet rich without becoming internet famous](https://x.com/IAmPascio/status/2125733046569599227) | observed |
| C316 | Ali Qureshi (@alixqureshi) | x | 114k views, 2,626 bookmarks | [I Built a Marketing Operating System Inside Claude Code](https://x.com/alixqureshi/status/2025969857041465373) | observed |
| C368 | Jukan @ SEMICON JAPAN (@jukan05) | x | 114k views, 417 bookmarks | [A rebuttal to Michael Burry: Why Nvidia isn’t the Cisco of the dot-com](https://x.com/jukan05/status/1994960719239139573) | observed |
| C319 | Andrew Lee (@startupandrew) | x | 108k views, 224 bookmarks | [Tasklet's 6 year "overnight success"](https://x.com/startupandrew/status/2018396943672889372) | observed |
| C229 | Leon Abboud (@leonabboud) | x | 108k views, 2,547 bookmarks | [I built a Marketing Supercomputer with Claude Code (Full Guide)](https://x.com/leonabboud/status/2020821834296414279) | observed |
| C327 | Tim Denning (@Tim_Denning) | x | 108k views, 1,907 bookmarks | [Your entire life will change when you realize you need more action, no](https://x.com/Tim_Denning/status/2066476403667714432) | observed |
| C415 | sophiepilley | substack | none yet | [Breaking the Agency Spell: Why I Walked Away from my £600K Agency (And](https://sophiepilley.substack.com/p/breaking-the-agency-spell-why-i-walked) | observed |
| C416 | notsosecretagent | substack | none yet | [Agent Representation: - by Sally Ekus](https://notsosecretagent.substack.com/p/agent-representation) | observed |
| C417 | verygoodproductizedguides | substack | none yet | [Famine Fix: Always-Be-Marketing System for When Clients Dry Up](https://verygoodproductizedguides.substack.com/p/famine-fix-always-be-marketing-system) | observed |
| C418 | dealmakers | substack | none yet | [Ask The Agent: Clients Leaving, Talent Teams, Management Contracts, Ro](https://dealmakers.substack.com/p/ask-the-agent-clients-leaving-talent) | observed |
| C419 | katecitron | substack | none yet | [How two ad execs left big agency life for AI-native JK](https://katecitron.substack.com/p/how-two-ad-executives-left-big-agency) | observed |
| C420 | steveblank | substack | none yet | [You Only Think They Work For You - Steve Blank](https://steveblank.substack.com/p/you-only-think-they-work-for-you) | observed |
| C421 | 10xsolo | substack | none yet | [Your Next Client Is Probably Someone You’ve Already Talked To](https://10xsolo.substack.com/p/your-next-client-is-probably-someone-youve-already-talked-to) | observed |
| C422 | sarahozolshore | substack | none yet | [The Client You're Calling Stuck Who Isn't](https://sarahozolshore.substack.com/p/the-client-whose-change-you-cant) | observed |
| C423 | thegtmnewsletter | substack | none yet | [Why a $1.2B Exit Felt Like Failure / Elias Torres, Agency](https://thegtmnewsletter.substack.com/p/gtm-197-ai-customer-organization-elias-torres-agency) | observed |
| C424 | notanotherceo | substack | none yet | [Cold outreach has changed. Here’s how to make it work today.](https://notanotherceo.substack.com/p/how-to-do-cold-outreach) | observed |
| C425 | andrewmarritt | substack | none yet | [The £4.4 Million Rejection Letter - by Andrew Marritt](https://andrewmarritt.substack.com/p/the-44-million-rejection-letter) | observed |
| C426 | lusheradvisory | substack | none yet | [Forrester 3Q26 Deep Dive: Repackaging Isn’t a Turnaround](https://lusheradvisory.substack.com/p/forrester-3q26-deep-dive-repackaging) | observed |
| C427 | gtmonday | substack | none yet | [Your ROI Playbook for 2024 - by GTMonday from GTM Partners](https://gtmonday.substack.com/p/your-roi-playbook-for-2024) | observed |
| C428 | themodernrecruiter | substack | none yet | [The Modern Recruiter #73: Building and Selling a $28 Million Recruitin](https://themodernrecruiter.substack.com/p/the-modern-recruiter-73-building) | observed |
| C429 | bloomvp | substack | none yet | [Let's churn it up 😉](https://bloomvp.substack.com/p/lets-churn-it-up-) | observed |
| C430 | pmassist | substack | none yet | [Churn Is the Real Growth Killer: Why Retention Beats Door Count](https://pmassist.substack.com/p/churn-is-the-real-growth-killer-why) | observed |
| C431 | gadallon | substack | none yet | [The Real Cost of Knowledge Worker Attrition - by Gad Allon](https://gadallon.substack.com/p/the-real-cost-of-knowledge-worker) | observed |
| C432 | rvnu | substack | none yet | [SaaS isn't Dead - It's An Overdue 'Product Market Fit' Conversation.](https://rvnu.substack.com/p/saas-isnt-dead-just-overdue-for-an) | observed |
| C433 | nobullshitfreelancing | substack | none yet | [10 red flags to look out for in potential freelance clients](https://nobullshitfreelancing.substack.com/p/10-red-flags-to-look-out-for-in-potential) | observed |
| C434 | smartpromptsforai | substack | none yet | [Prevent Client Churn with a Simple Email Sentiment Tracker](https://smartpromptsforai.substack.com/p/prevent-client-churn-with-a-simple) | observed |
| C435 | picturepractice | substack | none yet | [What to Do When an Agent Contacts You](https://picturepractice.substack.com/p/when-an-agent-contacts-you) | observed |
| C436 | servicebusinessacademy | substack | none yet | [Why Your Agency's Stuck - by John Doherty](https://servicebusinessacademy.substack.com/p/why-your-agencys-stuck) | observed |
| C437 | tejuadegokemd | substack | none yet | [Dissecting Locum Tenens Contracts (Part 2): Cancellation, Presentation](https://tejuadegokemd.substack.com/p/dissecting-locum-tenens-contracts-e5a) | observed |
| C438 | howtobeshitatbusiness | substack | none yet | [Breaching Contracts - by Tricia Fox](https://howtobeshitatbusiness.substack.com/p/breaching-contracts) | observed |
| C439 | valentineadvisors | substack | none yet | [Why That Innocuous Weekly Touch-Base Might Be A Warning Sign](https://valentineadvisors.substack.com/p/why-that-innocuous-weekly-touch-base) | observed |
| C440 | growtal | substack | none yet | [Marketing agency vs fractional specialist: when to fire your agency an](https://growtal.substack.com/p/marketing-agency-vs-fractional-specialist) | observed |
| C441 | shoileyi | substack | none yet | [5 things agency founders silently suffer from but will never tell you](https://shoileyi.substack.com/p/5-things-agency-founders-silently) | observed |
| C442 | thedesignersfieldguide | substack | none yet | [The $268B Design Boom Is Killing Design Agencies. Here's Why.](https://thedesignersfieldguide.substack.com/p/the-268b-design-boom-is-killing-design) | observed |
| C443 | ashleyharpp | substack | none yet | [AI Is reshaping how customers buy, renew & cut costs - what it means f](https://ashleyharpp.substack.com/p/ai-is-reshaping-how-customers-buy) | observed |
| C444 | growthexe | substack | none yet | [How to start an agency and scale it to $10K a month with any B2B offer](https://growthexe.substack.com/p/how-to-start-an-agency-and-scale) | observed |
| C445 | kevintpayne | substack | none yet | [The ROI Metric Stack: Which AI Metrics Actually Predict Retained Value](https://kevintpayne.substack.com/p/the-roi-metric-stack-which-ai-metrics) | observed |
| C446 | volarsite | substack | none yet | [Adding AI Audits as a Front-End Offer for Agencies](https://volarsite.substack.com/p/adding-ai-audits-as-a-front-end-offer) | observed |
| C447 | offsite | substack | none yet | [How to Convince Your Finance Team to Approve an Offsite (And Prove the](https://offsite.substack.com/p/how-to-convince-your-finance-team-to-approve-your-corporate-retreat-budget?action=share) | observed |
| C448 | neomamedia | substack | none yet | [Guide to Choosing a Performance Marketing Agency in Ahmedabad for Bett](https://neomamedia.substack.com/p/guide-to-choosing-a-performance-marketing) | observed |
| C449 | partnershipsinplay | substack | none yet | [How to prove the ROI of partner marketing (with real-world examples)](https://partnershipsinplay.substack.com/p/how-to-prove-the-roi-of-partner-marketing) | observed |

### Cannot take on more clients (79)

| Id | Creator | Platform | Reach number | Best item | Evidence |
|---|---|---|---|---|---|
| C234 | Nav Toor (@heynavtoor) | x | 12.2M views, 84k bookmarks | [How to set up Claude Cowork the right way(so it actually does your wor](https://x.com/heynavtoor/status/2026717574776631556) | observed |
| C280 | hoeem (@hooeem) | x | 9.0M views, 59k bookmarks | [I want to become a Claude architect (full course).](https://x.com/hooeem/status/2033198345045336559) | observed |
| C245 | Addy Osmani (@addyosmani) | x | 8.3M views, 52k bookmarks | [Your Ambition is your Agent's Bottleneck.](https://x.com/addyosmani/status/2128026328871952420) | observed |
| C231 | Rahul (@sairahul1) | x | 7.6M views, 2,446 bookmarks | [How to Build an AI Agent That Finds Clients While You Sleep](https://x.com/sairahul1/status/2057376104072298855) | observed |
| C242 | Corey Ganim (@coreyganim) | x | 5.3M views, 31k bookmarks | [Claude Cowork Masterclass for Beginners (full tutorial)](https://x.com/coreyganim/status/2028470330247803361) | observed |
| C241 | Ronin (@DeRonin_) | x | 4.4M views, 28k bookmarks | [How to become an AI Engineer in 6 months (RESOURCES)](https://x.com/DeRonin_/status/2033587293064204349) | observed |
| C240 | Khairallah AL-Awady (@eng_khairallah1) | x | 4.0M views, 11k bookmarks | [How to Build & Sell AI Automations That Generate $10K Per Month (Full ](https://x.com/eng_khairallah1/status/2050505874125529592) | observed |
| C341 | Bhanu Teja P (@pbteja1998) | x | 3.9M views, 31k bookmarks | [The Complete Guide to Building Mission Control: How We Built an AI Age](https://x.com/pbteja1998/status/2017662163540971756) | observed |
| C067 | Sahil Bloom (@SahilBloom) | x | 3.7M views, 18k bookmarks | [35 Things I Know At 35 I Wish I Knew At 25](https://x.com/SahilBloom/status/2010376554199572482) | observed |
| C252 | Rohit (@rohit4verse) | x | 3.6M views, 5,887 bookmarks | [The solo founder stack of 2026](https://x.com/rohit4verse/status/2047699770308014406) | observed |
| C315 | George from prodmgmt.world (@nurijanian) | x | 2.1M views, 13k bookmarks | [Curiosity Is Compound Interest for Your Brain](https://x.com/nurijanian/status/2005464379660411217) | observed |
| C356 | Bhavika Agarwal (@Ai_Tech_tool) | x | 1.2M views, 237 bookmarks | [I Built a Complete SaaS Blueprint in One Afternoon Using 7 AI Agents. ](https://x.com/Ai_Tech_tool/status/2060668807065325791) | observed |
| C361 | Shelpid.WI3M (@Shelpid_WI3M) | x | 1.1M views, 1,112 bookmarks | [Most people don't know Claude can analyze YouTube videos and PDFs dire](https://x.com/Shelpid_WI3M/status/2055615221046149125) | observed |
| C251 | Vikram Aditya (@viks_rum) | x | 915k views, 5,600 bookmarks | [The goldmine business of selling data to frontier labs](https://x.com/viks_rum/status/2077650169265590727) | observed |
| C005 | Alex Vacca (@itsalexvacca) | linkedin/x | 871k views, 6,275 bookmarks | [How to Build Services-as-Software Business ](https://x.com/itsalexvacca/status/2044502868556992937) | observed |
| C255 | CyrilXBT (@cyrilXBT) | x | 849k views, 6,425 bookmarks | [How to Become a Claude Architect in 6 Months (Full course)](https://x.com/cyrilXBT/status/2034634956643737701) | observed |
| C343 | YanXbt (@Yan_xbt) | x | 708k views, 1,764 bookmarks | [15 LEVELS OF HERMES AGENT. FROM CHATBOT TO 24/7 AUTONOMOUS SYSTEM.](https://x.com/Yan_xbt/status/2068629714776756339) | observed |
| C247 | Ridark (@ridark_eth) | x | 702k views, 704 bookmarks | [How to Make $11,000 a Month with Computer Vision Using AI](https://x.com/ridark_eth/status/2069392944252022788) | observed |
| C358 | Kanika (@KanikaBK) | x | 582k views, 1,455 bookmarks | [Loop Engineering: 10 Ways I went from an average Prompter to System Bu](https://x.com/KanikaBK/status/2080540888485544439) | observed |
| C342 | Hamza Khalid (@humzaakhalid) | x | 569k views, 1,571 bookmarks | [100 Tips & Tricks for Building Your Personal AI Agent](https://x.com/humzaakhalid/status/2080954210456334798) | observed |
| C311 | Alex Prompter (@alex_prompter) | x | 536k views, 6,703 bookmarks | [ karpathy's second brain: how to build it](https://x.com/alex_prompter/status/2041265656893489419) | observed |
| C293 | Adrian Solarz (@adriansolarzz) | x | 408k views, 2,702 bookmarks | [how to turn nano banana pro + grok imagine + IG into a $100M money mak](https://x.com/adriansolarzz/status/2023179844150845441) | observed |
| C235 | ericosiu (@ericosiu) | x | 375k views, 2,999 bookmarks | [Karpathy's Autonomous AI Can Make You 701x Faster. It's The Future of ](https://x.com/ericosiu/status/2030758253395951958) | observed |
| C228 | paolo trivellato (@paolo_scales) | x | 341k views, 3,173 bookmarks | [the psychology behind viral linkedin content ](https://x.com/paolo_scales/status/2035437083175592061) | observed |
| C322 | lauren (@poteto) | x | 321k views, 3,216 bookmarks | [Loops You Can Trust](https://x.com/poteto/status/2069824386283319343) | observed |
| C291 | Tom (@tomcrawshaw01) | x | 297k views, 3,231 bookmarks | [The last n8n tutorial you'll ever need (2026 edition)](https://x.com/tomcrawshaw01/status/2011804665147449652) | observed |
| C230 | Dimitar Angelov (@dimitarangg) | x | 292k views, 3,025 bookmarks | [how to book 60+ calls/mo by automating cold outreach with clawdbot (x ](https://x.com/dimitarangg/status/2022410074593939657) | observed |
| C359 | Gabriel Chua (@gabrielchua) | x | 268k views, 2,735 bookmarks | [Skills, Explained: Why Folders of Markdown Files Are So Effective ](https://x.com/gabrielchua/status/2026687426593436066) | observed |
| C344 | Kyronis (@kyronis_talks) | x | 264k views, 52 bookmarks | [The Loop Is the New Prompt](https://x.com/kyronis_talks/status/2081044596990050304) | observed |
| C261 | m0h (@exploraX_) | x | 237k views, 1,688 bookmarks | [How to Start a 6–7 Figure Solo AI Business in 2026 (Full Guide) ](https://x.com/exploraX_/status/2055559252744290358) | observed |
| C357 | Jibran (@Jibran_05) | x | 237k views, 1,422 bookmarks | [My AI agent got me 60 million views and #1 in the AppStore in 3 days (](https://x.com/Jibran_05/status/2036118330004636070) | observed |
| C347 | Jack Raines (@Jack_Raines) | x | 235k views, 713 bookmarks | [What Comes Next? ](https://x.com/Jack_Raines/status/2021333416524865710) | observed |
| C321 | Shivam Bhadani (@shivambhadani_) | x | 235k views, 3,879 bookmarks | [Learning Backend Development from Zero to Advanced Using First Princip](https://x.com/shivambhadani_/status/2020504631697391736) | observed |
| C237 | Zephyr (@Zephyr_hg) | x | 226k views, 1,258 bookmarks | [The $47K/Month AI Business Hidden Inside Every Local Service Industry ](https://x.com/Zephyr_hg/status/2047943453175120151) | observed |
| C297 | MONTE (@fromzerotomill) | x | 213k views, 1,932 bookmarks | [List of 10+ untapped faceless info niches](https://x.com/fromzerotomill/status/2024750418837066111) | observed |
| C360 | leopardracer (@leopardracer) | x | 197k views, 2,848 bookmarks | [How to build Claude Skills 2.0 Better than 99% of People](https://x.com/leopardracer/status/2035999459729895493) | observed |
| C320 | The White House (@WhiteHouse) | x | 155k views, 58 bookmarks | [President Trump Names Decorated Green Beret & UN Ambassador Mike Waltz](https://x.com/WhiteHouse/status/2130069047333298455) | observed |
| C072 | Dickie Bush (@dickiebush) | x | 150k views, 1,789 bookmarks | [How To Turn 1 Idea Into A $2,000,000 Digital Product](https://x.com/dickiebush/status/2046205778743513309) | observed |
| C323 | Amit Shekhar (@amitiitbhu) | x | 141k views, 1,545 bookmarks | [How does vLLM work?](https://x.com/amitiitbhu/status/2069384034074107905) | observed |
| C348 | Contra Labs (@contralabs) | x | 132k views, 641 bookmarks | [In Claude Design, your opening prompt decides the ceiling.](https://x.com/contralabs/status/2057499790825463947) | observed |
| C288 | NeilXbt (@neil_xbt) | x | 129k views, 756 bookmarks | [With Just A Laptop And Claude You Can Earn $100,000. Here Is How.](https://x.com/neil_xbt/status/2047661862481691005) | observed |
| C246 | Nicholas Dulait (@NicholasDulait) | x | 128k views, 873 bookmarks | [SEO Engineering: One Bot, Five Departments, an Entire Agency](https://x.com/NicholasDulait/status/2126266913319739827) | observed |
| C232 | zack (@whotfiszackk) | x | 128k views, 2,961 bookmarks | [reddit + claude + $30 info product = multi 6-figs ](https://x.com/whotfiszackk/status/2009506148781838443) | observed |
| C346 | Anthony Kennada (@akennada) | x | 127k views, 33 bookmarks | [We’re Investing Trillions in AI. Almost Nothing in the Humans Using It](https://x.com/akennada/status/2006425714783052016) | observed |
| C289 | Meta Alchemist (@meta_alchemist) | x | 126k views, 569 bookmarks | [20 Hackathons For Vibe Coders With Big Prize Pools & How To Win Them](https://x.com/meta_alchemist/status/2049846781576622570) | observed |
| C345 | RYAN SEAN ADAMS (@RyanSAdams) | x | 125k views, 408 bookmarks | [How a Reboot Fixed My Burnout and Upgraded My Mind](https://x.com/RyanSAdams/status/1915115437505049055) | observed |
| C327 | Tim Denning (@Tim_Denning) | x | 108k views, 1,907 bookmarks | [Your entire life will change when you realize you need more action, no](https://x.com/Tim_Denning/status/2066476403667714432) | observed |
| C417 | verygoodproductizedguides | substack | none yet | [Famine Fix: Always-Be-Marketing System for When Clients Dry Up](https://verygoodproductizedguides.substack.com/p/famine-fix-always-be-marketing-system) | observed |
| C422 | sarahozolshore | substack | none yet | [The Client You're Calling Stuck Who Isn't](https://sarahozolshore.substack.com/p/the-client-whose-change-you-cant) | observed |
| C436 | servicebusinessacademy | substack | none yet | [Why Your Agency's Stuck - by John Doherty](https://servicebusinessacademy.substack.com/p/why-your-agencys-stuck) | observed |
| C461 | open | substack | none yet | [Founder-Led Sales is Breaking Your Growth - Abloom](https://open.substack.com/pub/brookeduffy/p/founder-led-sales-is-breaking-your?r=1alfum) | observed |
| C482 | gthlp | substack | none yet | [Why Agency Founders Become the Bottleneck - by Ananya KS](https://gthlp.substack.com/p/why-agency-founders-become-the-bottleneck) | observed |
| C506 | businessanalytics | substack | none yet | [Client signed Friday. Fully onboarded Sunday](https://businessanalytics.substack.com/p/client-signed-friday-fully-onboarded) | observed |
| C507 | thathelpfulchick | substack | none yet | [<![CDATA[Angela Hall]]>](https://thathelpfulchick.substack.com/feed) | observed |
| C508 | businessappraisal | substack | none yet | [The Founder Bottleneck: How Owners Accidentally Limit Growth](https://businessappraisal.substack.com/p/the-founder-bottleneck-how-owners) | observed |
| C509 | danmartell | substack | none yet | [How to Find the One Bottleneck Capping Your Business (Even When Ten Th](https://danmartell.substack.com/p/how-to-find-the-bottleneck-in-your-business) | observed |
| C510 | founderledmarketer | substack | none yet | [Solopreneurs, Before Doing Marketing, Do This](https://founderledmarketer.substack.com/p/solopreneurs-before-doing-marketing) | observed |
| C511 | kimargetsinger | substack | none yet | [240. ONE Question to avoid the feast and famine cycle and keep your cl](https://kimargetsinger.substack.com/p/240-one-question-to-avoid-the-feast) | observed |
| C512 | natesnewsletter | substack | none yet | [The COMPLETE "Wait, I Can Use Claude Code?!" Guide (Yes, you can — eve](https://natesnewsletter.substack.com/p/the-complete-wait-i-can-use-claude) | observed |
| C513 | charliehills | substack | none yet | [Claude Code Tutorial: Beginner to Advanced](https://charliehills.substack.com/p/claude-code-beginner-advanced) | observed |
| C514 | sendfull | substack | none yet | [ep. 94. How a Leading Health Tech UX Researcher Decides What to Delega](https://sendfull.substack.com/p/ep-93-how-a-leading-health-tech-ux) | observed |
| C515 | aimaker | substack | none yet | [The Ultimate Guide to Building Your Agentic AI Workflow With Claude Co](https://aimaker.substack.com/p/claude-cowork-review-agentic-ai-guide) | observed |
| C516 | kenhuangus | substack | none yet | [Your AI Strategy Needs a Degraded Mode - by Ken Huang](https://kenhuangus.substack.com/p/your-ai-strategy-needs-a-degraded) | observed |
| C517 | sidsaladi | substack | none yet | [OpenClaw Use Cases Part 2: 50+ Real Ways People Are Running Their Live](https://sidsaladi.substack.com/p/openclaw-use-cases-part-2-50-real) | observed |
| C518 | aicustomerresearch | substack | none yet | [The difficulty worth keeping when using AI](https://aicustomerresearch.substack.com/p/the-difficulty-worth-keeping-when) | observed |
| C519 | patoupivots | substack | none yet | [Value-Based Pricing for Agencies: How to Stop Selling Hours.](https://patoupivots.substack.com/p/value-based-pricing-agencies) | observed |
| C520 | prsarahevans | substack | none yet | [Two Thirds Of Agencies Still Bill By The Hour For Work That No Longer ](https://prsarahevans.substack.com/p/two-thirds-of-agencies-still-bill) | observed |
| C521 | marketingeconomics | substack | none yet | [3 New Agency Models Taking Over After Procurement Destroyed Media Marg](https://marketingeconomics.substack.com/p/3-new-agency-models-taking-over-after) | observed |
| C522 | michaelfarmer | substack | none yet | [Output-Based Pricing for Creative Agencies Restores Profitability Afte](https://michaelfarmer.substack.com/p/output-based-pricing-for-creative) | observed |
| C523 | madisonandwall | substack | none yet | [Agencies and Principal-Based Trading: New Omnicom Disclosures Help Ind](https://madisonandwall.substack.com/p/agencies-and-principal-based-trading) | observed |
| C524 | marcosnewsletter | substack | none yet | [Who Should Own an AI Agent? Hand It to the Team](https://marcosnewsletter.substack.com/p/ai-agent-builder-bottleneck) | observed |
| C525 | joeapfelbaum | substack | none yet | [How Agencies Will Thrive in the Age of AI](https://joeapfelbaum.substack.com/p/how-agencies-will-thrive-in-the-age) | observed |
| C526 | kcsinclair42 | substack | none yet | [Delegation Skills: The Key to Mastering Agentic AI](https://kcsinclair42.substack.com/p/delegation-skills-the-key-to-mastering) | observed |
| C527 | travispomposello | substack | none yet | [Run Your Agency Like A Three-Star Kitchen](https://travispomposello.substack.com/p/run-your-agency-like-a-three-star) | observed |
| C528 | superunker | substack | none yet | [Don't Marry AI, Date It First - by Yaohong Chng](https://superunker.substack.com/p/dont-marry-ai-date-it-first) | observed |
| C529 | rationaloptimistsociety | substack | none yet | [AI agents explained: How I actually use them](https://rationaloptimistsociety.substack.com/p/ai-agents-explained-how-i-actually) | observed |
| C530 | sfwunlocked | substack | none yet | [The Bleeding Reckoning: The Gap Between AI-Enabled Agencies and Everyo](https://sfwunlocked.substack.com/p/the-bleeding-reckoning-the-gap-between) | observed |
| C531 | lowcodeagency | substack | none yet | [The AI Agent Companies Getting It Right in 2026](https://lowcodeagency.substack.com/p/the-ai-agent-companies-getting-it) | observed |
| C532 | sensemakerforbusiness | substack | none yet | [How I’d structure an ad agency today*](https://sensemakerforbusiness.substack.com/p/how-id-structure-an-ad-agency-today) | observed |

### Selling stops without the founder (55)

| Id | Creator | Platform | Reach number | Best item | Evidence |
|---|---|---|---|---|---|
| C095 | Dan Koe (@thedankoe) | x | 450.9M views, 1.4M bookmarks | [How to fix your entire life in 1 day](https://x.com/thedankoe/status/2010751592346030461) | observed |
| C077 | Greg Isenberg (@gregisenberg) | x/linkedin | 11.1M views, 112k bookmarks | [How to get dangerously good with AI agents (Claude, Grok Bot, Gemini e](https://x.com/gregisenberg/status/2128546860163879229) | observed |
| C365 | Alex Bouaziz (@Bouazizalex) | x | 5.2M views, 7,514 bookmarks | [You can build a $10B+ company fully remotely](https://x.com/Bouazizalex/status/2020159203382550530) | observed |
| C249 | Ira Bodnar (@irabukht) | x | 4.5M views, 13k bookmarks | [Claude just killed our startup](https://x.com/irabukht/status/2025846968245948795) | observed |
| C225 | Machina (@EXM7777) | x | 4.2M views, 31k bookmarks | [how to master AI in 30 days (the exact roadmap)](https://x.com/EXM7777/status/2016160442603995321) | observed |
| C243 | Nick Spisak (@NickSpisak_) | x | 3.2M views, 19k bookmarks | [How to build a company run entirely by AI agents (free, open source, 5](https://x.com/NickSpisak_/status/2033518072724705437) | observed |
| C364 | Giuliano (@GiulianoMana) | x | 632k views, 4,591 bookmarks | [39 unconventional ideas that will rewire your brain](https://x.com/GiulianoMana/status/2058186743543656783) | observed |
| C325 | winkle. (@w1nklerr) | x | 478k views, 494 bookmarks | [20 Rules to Make Your First $10,000 on Claude (Before Anyone Else Figu](https://x.com/w1nklerr/status/2055029018517250123) | observed |
| C059 | Chris (coldemailchris) (@coldemailchris) | x | 416k views, 3,972 bookmarks | [Breakdown Of Ramp's $60B Outbound GTM Strategy](https://x.com/coldemailchris/status/2124591211985952946) | observed |
| C004 | Michel Lieben (@MichLieben) | linkedin/x | 364k views, 2,878 bookmarks | [The GTM Flywheel Behind $7M ARR (And Why We Killed Our Outbound Engine](https://x.com/MichLieben/status/2032479501842801080) | observed |
| C228 | paolo trivellato (@paolo_scales) | x | 341k views, 3,173 bookmarks | [the psychology behind viral linkedin content ](https://x.com/paolo_scales/status/2035437083175592061) | observed |
| C230 | Dimitar Angelov (@dimitarangg) | x | 292k views, 3,025 bookmarks | [how to book 60+ calls/mo by automating cold outreach with clawdbot (x ](https://x.com/dimitarangg/status/2022410074593939657) | observed |
| C362 | Mher K (@mhkrlabs) | x | 288k views, 11 bookmarks | [How To Grow Your Agency Without Signing New Clients (FULL SAUCE)](https://x.com/mhkrlabs/status/2129972929270288525) | observed |
| C363 | P (@imthebigp) | x | 249k views, 834 bookmarks | [Art of Hiring](https://x.com/imthebigp/status/2038395912175935980) | observed |
| C328 | X Academy  (@joinxacademy) | x | 219k views, 1,787 bookmarks | [Everyone should build a High-Profit One-Person Empire™ ](https://x.com/joinxacademy/status/2070855856959209986) | observed |
| C072 | Dickie Bush (@dickiebush) | x | 150k views, 1,789 bookmarks | [How To Turn 1 Idea Into A $2,000,000 Digital Product](https://x.com/dickiebush/status/2046205778743513309) | observed |
| C264 | deno (@denohawari) | x | 135k views, 902 bookmarks | [How To Rank On ChatGPT in 100 Days (Complete Roadmap)](https://x.com/denohawari/status/2051631168567885892) | observed |
| C246 | Nicholas Dulait (@NicholasDulait) | x | 128k views, 873 bookmarks | [SEO Engineering: One Bot, Five Departments, an Entire Agency](https://x.com/NicholasDulait/status/2126266913319739827) | observed |
| C232 | zack (@whotfiszackk) | x | 128k views, 2,961 bookmarks | [reddit + claude + $30 info product = multi 6-figs ](https://x.com/whotfiszackk/status/2009506148781838443) | observed |
| C326 | Chris (@everestchris6) | x | 118k views, 1,780 bookmarks | [make money with AI agents on reddit (full guide)](https://x.com/everestchris6/status/2086455451429060984) | observed |
| C327 | Tim Denning (@Tim_Denning) | x | 108k views, 1,907 bookmarks | [Your entire life will change when you realize you need more action, no](https://x.com/Tim_Denning/status/2066476403667714432) | observed |
| C324 | Internet Leverage ∞ (@intleverage) | x | 103k views, 551 bookmarks | [The 280-character habit that'll make you financially free by 2027](https://x.com/intleverage/status/2074109950188470419) | observed |
| C451 | boutsalis | substack | none yet | [I tried Alex Hormozi’s $100M Leads Playbook in my business](https://boutsalis.substack.com/p/i-tried-alex-hormozis-100m-leads) | observed |
| C461 | open | substack | none yet | [Founder-Led Sales is Breaking Your Growth - Abloom](https://open.substack.com/pub/brookeduffy/p/founder-led-sales-is-breaking-your?r=1alfum) | observed |
| C467 | matthewmetros | substack | none yet | [🔄 Stop Riding the Revenue Rollercoaster: A Founder's Guide to Predicta](https://matthewmetros.substack.com/p/stop-riding-the-revenue-rollercoaster) | observed |
| C476 | moderngtmosforfounders | substack | none yet | [Your First Sales Hire: AE, SDR, or Something Else Entirely?](https://moderngtmosforfounders.substack.com/p/your-first-sales-hire-ae-sdr-or-something) | observed |
| C477 | settingthepace | substack | none yet | [Why Your Revenue Is Founder-Dependent and How to Tell If You Are the B](https://settingthepace.substack.com/p/why-your-revenue-is-founder-dependent) | observed |
| C478 | growthdecode | substack | none yet | [Scale SaaS: From Founder-Led Sales to a Predictable Revenue Machine](https://growthdecode.substack.com/p/the-unstoppable-system-how-to-scale) | observed |
| C479 | thegrindhotlinedispatch | substack | none yet | [B2B Sales in 2026: Three Reasons Your Revenue Is Stuck](https://thegrindhotlinedispatch.substack.com/p/b2b-sales-in-2026-three-reasons-your) | observed |
| C480 | healthvc | substack | none yet | [The Founder Bottleneck - by Martyn Eeles - HealthVC](https://healthvc.substack.com/p/the-founder-bottleneck) | observed |
| C481 | kathrynoday | substack | none yet | [Transitioning Away From Founder-Led Sales? (Read This First!)](https://kathrynoday.substack.com/p/transitioning-away-from-founder-led) | observed |
| C482 | gthlp | substack | none yet | [Why Agency Founders Become the Bottleneck - by Ananya KS](https://gthlp.substack.com/p/why-agency-founders-become-the-bottleneck) | observed |
| C483 | scalingwithsoul | substack | none yet | [Sell It Yourself, Dammit: The Case For Founder-Led Sales](https://scalingwithsoul.substack.com/p/sell-it-yourself-dammit-the-case) | observed |
| C484 | rileyvollmer | substack | none yet | [Just Hire a Sales Guy - The Clarity Signal](https://rileyvollmer.substack.com/p/just-hire-a-sales-guy) | observed |
| C485 | charlesandsystems | substack | none yet | [Founder Wisdom, chapter 5: selling](https://charlesandsystems.substack.com/p/founder-wisdom-chapter-5-selling) | observed |
| C486 | sacks | substack | none yet | [Simple Math to Set Up a Sales Team](https://sacks.substack.com/p/simple-math-to-set-up-a-sales-team) | observed |
| C487 | 21hats | substack | none yet | [When Do You Hire Your First Salesperson? - by Loren Feldman](https://21hats.substack.com/p/when-do-you-hire-your-first-salesperson) | observed |
| C488 | mehdeeka | substack | none yet | [How to get started with outbound sales, from the marketing side!](https://mehdeeka.substack.com/p/outbound-with-travis) | observed |
| C489 | lg | substack | none yet | [The Art and Excellence of Sales - by Julie Zhuo](https://lg.substack.com/p/the-art-and-excellence-of-sales) | observed |
| C490 | rajaskogland | substack | none yet | [You Are The Product. You don't have to be the business.](https://rajaskogland.substack.com/p/you-are-the-product-you-dont-have) | observed |
| C491 | cloud | substack | none yet | [A 10-Minute Inbound Booking, a 46-of-50 AEO Score, and Why First ...](https://cloud.substack.com/p/the-agent-led-growth-playbook-a-10) | observed |
| C492 | yconsulting | substack | none yet | [SuperAgent: The AI Revolution Poised to Transform Real Estate](https://yconsulting.substack.com/p/superagent-the-ai-revolution-poised) | observed |
| C493 | hellooperator | substack | none yet | [Don't Drop The Ball - Part 1 - by Paul Stansik - Hello Operator](https://hellooperator.substack.com/p/dont-drop-the-ball-part-1) | observed |
| C494 | nextplayso | substack | none yet | [Should you join: Revin - next play](https://nextplayso.substack.com/p/should-you-join-revin) | observed |
| C495 | immacollective | substack | none yet | [When relationships fall through the cracks - IMMA Collective](https://immacollective.substack.com/p/when-relationships-fall-through-the) | observed |
| C496 | dusttodigital | substack | none yet | [About - Dust-to-Digital](https://dusttodigital.substack.com/about) | observed |
| C497 | wesley | substack | none yet | [209 ☼ David Allen Interview: Structure That Enhances Creativity](https://wesley.substack.com/p/209-david-allen-creativity-structure) | observed |
| C498 | theshitaboutwriting | substack | none yet | [✨Book promotion, finding a PR hook, and querying as dating, oh my!✨](https://theshitaboutwriting.substack.com/p/book-promotion-finding-a-pr-hook) | observed |
| C499 | globallegalmarket | substack | none yet | [Let go to grow your SME law firm](https://globallegalmarket.substack.com/p/let-go-to-get-more) | observed |
| C500 | paulgassee | substack | none yet | [The Greatest Sales Mistakes Founders Make - by Paul Gassée](https://paulgassee.substack.com/p/the-greatest-sales-mistakes-founders) | observed |
| C501 | carlyhillcoaching | substack | none yet | [How to Break Founder Dependence Without Building a Bloated Team](https://carlyhillcoaching.substack.com/p/how-to-break-founder-dependence-without) | observed |
| C502 | gtmuniverse | substack | none yet | [Founder-Led Sales: The Complete Guide for Early-Stage B2B](https://gtmuniverse.substack.com/p/founder-led-sales-the-complete-guide) | observed |
| C503 | thegrowgiversproject | substack | none yet | [What Happened When Your Business Was Fun & Your Revenues Were Growing.](https://thegrowgiversproject.substack.com/p/what-happened-when-your-business) | observed |
| C504 | darrenyee | substack | none yet | [How to Actually Talk to Customers - by Darren Yee](https://darrenyee.substack.com/p/how-to-actually-talk-to-customers) | observed |
| C505 | sergiopereira | substack | none yet | [The best Fractional CTO engagements are no longer retainers](https://sergiopereira.substack.com/p/the-best-fractional-cto-engagements) | observed |

### Not enough new buyers coming in (49)

| Id | Creator | Platform | Reach number | Best item | Evidence |
|---|---|---|---|---|---|
| C329 | gemchanger (@gemchange_ltd) | x | 21.4M views, 3,680 bookmarks | [GTA 6 Is Your Retirement Plan](https://x.com/gemchange_ltd/status/2067663941547807022) | observed |
| C266 | darkzodchi (@zodchiii) | x | 7.0M views, 41k bookmarks | [Top 50 Claude Skills & GitHub  Repos for AI — The Only List You  Need.](https://x.com/zodchiii/status/2034924354337714642) | observed |
| C318 | Achilles (@achillesx) | x | 6.2M views, 41k bookmarks | [How to become dangerously attractive in 60 days](https://x.com/achillesx/status/2012900090420040160) | observed |
| C340 | Vijay Pande (@vijaypande) | x | 2.0M views, 1,782 bookmarks | [Let It Crash:  How to Steer What Comes After](https://x.com/vijaypande/status/2071943432709558343) | observed |
| C334 | Open Minded Approach (@OMApproach) | x | 570k views, 490 bookmarks | [The Catastrophic Past They Don’t Want You Thinking About](https://x.com/OMApproach/status/2015028198107476450) | observed |
| C228 | paolo trivellato (@paolo_scales) | x | 341k views, 3,173 bookmarks | [the psychology behind viral linkedin content ](https://x.com/paolo_scales/status/2035437083175592061) | observed |
| C224 | George Clements (@georgeclem) | x | 315k views, 1,356 bookmarks | [How I Set Up a New Meta Ads Campaign for My Agency in 2026 (step-by-st](https://x.com/georgeclem/status/2053250110545334519) | observed |
| C222 | EP (@eptwts) | x | 311k views, 3,645 bookmarks | [distribution 101: how to sell your products](https://x.com/eptwts/status/2082083321383997553) | observed |
| C331 | Russian Market (@runews) | x | 246k views, 23 bookmarks | [Dubai's Real Estate Crash: Echoes of 2008 Haunt the 2026 Collapse ](https://x.com/runews/status/2033443143471755618) | observed |
| C330 | Wintermute (@wintermute_t) | x | 230k views, 321 bookmarks | [Crypto underperforms other asset classes despite supportive macro back](https://x.com/wintermute_t/status/1985631560021000352) | observed |
| C328 | X Academy  (@joinxacademy) | x | 219k views, 1,787 bookmarks | [Everyone should build a High-Profit One-Person Empire™ ](https://x.com/joinxacademy/status/2070855856959209986) | observed |
| C339 | Hannah Ward  Mom (x3) / Learning Designer (@HannahWardEdu) | x | 187k views, 742 bookmarks | [My Top 100 Read Aloud Picture Books (Time Tested!) ](https://x.com/HannahWardEdu/status/2014172141030121502) | observed |
| C337 | Kris (@KrisAbdelmessih) | x | 177k views, 579 bookmarks | [the sound of inevitability ](https://x.com/KrisAbdelmessih/status/2084035835545153800) | observed |
| C332 | RTX Media (@RTXSportsMedia) | x | 154k views, 48 bookmarks | [How Italy built Ghana's golden generation and why the machine stopped](https://x.com/RTXSportsMedia/status/2085407427105620217) | observed |
| C303 | LIVE (Oliver Henry) | x | 144k views, 510 bookmarks | [Using Grok As A News/Events Sentiment Analysis For Stocks!](https://x.com/BrianRoemmele/status/2009284596010303539) | observed |
| C333 | AP Research (@AlphaPicks) | x | 138k views, 2,540 bookmarks | [Second-Order Thinking Is the Only Edge Left](https://x.com/AlphaPicks/status/2006327082922524786) | observed |
| C335 | Chamath Palihapitiya (@chamath) | x | 136k views, 436 bookmarks | [Deep Dive: The First Voluntary Population Crisis in History](https://x.com/chamath/status/2033239656972816422) | observed |
| C338 | Aaron Everitt (@loanly_hipster) | x | 112k views, 25 bookmarks | [Waiting For Breadlines](https://x.com/loanly_hipster/status/2008188340504547789) | observed |
| C336 | Haris Ebrat (@HarisEbrat) | x | 111k views, 8 bookmarks | [The Fastest Way to Lose on Prediction Market](https://x.com/HarisEbrat/status/2050228376724533700) | observed |
| C417 | verygoodproductizedguides | substack | none yet | [Famine Fix: Always-Be-Marketing System for When Clients Dry Up](https://verygoodproductizedguides.substack.com/p/famine-fix-always-be-marketing-system) | observed |
| C421 | 10xsolo | substack | none yet | [Your Next Client Is Probably Someone You’ve Already Talked To](https://10xsolo.substack.com/p/your-next-client-is-probably-someone-youve-already-talked-to) | observed |
| C424 | notanotherceo | substack | none yet | [Cold outreach has changed. Here’s how to make it work today.](https://notanotherceo.substack.com/p/how-to-do-cold-outreach) | observed |
| C436 | servicebusinessacademy | substack | none yet | [Why Your Agency's Stuck - by John Doherty](https://servicebusinessacademy.substack.com/p/why-your-agencys-stuck) | observed |
| C450 | garethhealey | substack | none yet | [Marketing agencies that can’t market themselves](https://garethhealey.substack.com/p/marketing-agencies-that-cant-market) | observed |
| C451 | boutsalis | substack | none yet | [I tried Alex Hormozi’s $100M Leads Playbook in my business](https://boutsalis.substack.com/p/i-tried-alex-hormozis-100m-leads) | observed |
| C452 | thecoachscmo | substack | none yet | [You've Maxed Out Referrals. Now What? - by Scott Danish](https://thecoachscmo.substack.com/p/youve-maxed-out-referrals-now-what) | observed |
| C453 | thewmx | substack | none yet | [Price Is the Number. Value Is Where It Comes From.](https://thewmx.substack.com/p/price-is-the-number-value-is-where) | observed |
| C454 | martinebongue | substack | none yet | [How we stopped chasing clients and they started chasing us](https://martinebongue.substack.com/p/how-he-booked-5-qualified-calls-a) | observed |
| C455 | letstalkreferrals | substack | none yet | [Breaking the Feast or Famine Cycle in Your Business](https://letstalkreferrals.substack.com/p/breaking-the-feast-or-famine-cycle-in-your-business) | observed |
| C456 | omaroakes | substack | none yet | [Too many 'marketing' agencies?](https://omaroakes.substack.com/p/too-many-marketing-agencies) | observed |
| C457 | fractionalfridays | substack | none yet | [How I uncover leads I'd love to work with - Fractional Fridays](https://fractionalfridays.substack.com/p/how-i-uncover-leads-id-love-to-work) | observed |
| C458 | sarahsnewsletter | substack | none yet | [Marketing Attribution: A Guided Map for Success](https://sarahsnewsletter.substack.com/p/marketing-attribution-a-guided-map) | observed |
| C459 | thedatadriventrades | substack | none yet | [LLM Leads Hit a Record 2.15% of Organic Search in June](https://thedatadriventrades.substack.com/p/llm-leads-hit-a-record-215-of-organic) | observed |
| C460 | acquisitionx | substack | none yet | [Inside the Service Delivery System of a 100-Client Lead Gen Agency](https://acquisitionx.substack.com/p/inside-the-service-delivery-system) | observed |
| C461 | open | substack | none yet | [Founder-Led Sales is Breaking Your Growth - Abloom](https://open.substack.com/pub/brookeduffy/p/founder-led-sales-is-breaking-your?r=1alfum) | observed |
| C462 | melaniegoodmanlinkedinconsultant | substack | none yet | [How to get more LinkedIn referrals: the PEGS Method](https://melaniegoodmanlinkedinconsultant.substack.com/p/linkedin-referrals) | observed |
| C463 | thestrategystack | substack | none yet | [30 AI Tools for Lead Generation & Client Acquisition (2026)](https://thestrategystack.substack.com/p/best-ai-client-acquisition-lead-generation-tools-2026) | observed |
| C464 | dataanalysis | substack | none yet | [Use Client-Side And Server-Side Data For Data Science and Analytics](https://dataanalysis.substack.com/p/when-to-use-client-side-or-server-2f1) | observed |
| C465 | growthwithalex | substack | none yet | [The B2B SaaS Outbound, CRM & RevOps Stack for 2026](https://growthwithalex.substack.com/p/the-b2b-saas-outbound-crm-and-revops) | observed |
| C466 | b2bpricinginsights | substack | none yet | [Analysing Rippling's Cold Email Outbound - by Henryberry801](https://b2bpricinginsights.substack.com/p/analysing-ripplings-cold-email-outbound) | observed |
| C467 | matthewmetros | substack | none yet | [🔄 Stop Riding the Revenue Rollercoaster: A Founder's Guide to Predicta](https://matthewmetros.substack.com/p/stop-riding-the-revenue-rollercoaster) | observed |
| C468 | jed | substack | none yet | [53: Email Deliverability 101 - by Jed Mahrle](https://jed.substack.com/p/53-email-deliverability-101) | observed |
| C469 | schoolofsdr | substack | none yet | [Your cold email shouldn't pitch. It should prove.](https://schoolofsdr.substack.com/p/your-cold-email-shouldnt-pitch-it) | observed |
| C470 | thegtmengineer | substack | none yet | [The Winning Cold Outbound Formula with Eric Nowoslawski, Founder of Gr](https://thegtmengineer.substack.com/p/the-winning-cold-outbound-formula) | observed |
| C471 | saasyasfuck | substack | none yet | [Ep 24: Cold emails that actually work with James Milsom from Hunter.io](https://saasyasfuck.substack.com/p/ep-24-cold-emails-that-actually-work) | observed |
| C472 | futureinsidernews | substack | none yet | [Your Cold Email Works. Your List Doesn’t. Here’s How I Built 500 Perfe](https://futureinsidernews.substack.com/p/your-cold-email-works-your-list-doesnt) | observed |
| C473 | metricstack | substack | none yet | [Delivery vs deliverability: email bounce rate explored in-depth](https://metricstack.substack.com/p/edition-29) | observed |
| C474 | movingforward | substack | none yet | [🔹 How to Replace Word-of-Mouth with a Scalable Growth Strategy](https://movingforward.substack.com/p/how-to-replace-word-of-mouth-with) | observed |
| C475 | wrestlingagainsttime | substack | none yet | [Visibility Without Strategy Is Just Noise](https://wrestlingagainsttime.substack.com/p/visibility-does-not-equal-viability) | observed |

## 4. Format models (broad, not about a segment)

### X Articles, by best views (49)

| Id | Creator | Reach number | Best item | Earlier list |
|---|---|---|---|---|
| C276 | Akshay  (@akshay_pachaar) | 12.3M views, 43k bookmarks, 2 Articles logged | [Anatomy of the .claude/ folder](https://x.com/akshay_pachaar/status/2035341800739877091) |  |
| C267 | Creators (@XCreators) | 11.4M views, 5,797 bookmarks, 1 Articles logged | [Original Content Rewards Program](https://x.com/XCreators/status/2085835082166653393) |  |
| C279 | Codez (@0xCodez) | 9.9M views, 24k bookmarks, 4 Articles logged | [Loop engineering: the 14-step roadmap from prompter to loop designer. ](https://x.com/0xCodez/status/2064374643729773029) |  |
| C281 | Defileo (@defileo) | 7.4M views, 44k bookmarks, 1 Articles logged | [Claude + Obsidian have to be illegal](https://x.com/defileo/status/2042241063612502162) |  |
| C282 | Thariq (@trq212) | 7.1M views, 43k bookmarks, 3 Articles logged | [Lessons from Building Claude Code: How We Use Skills ](https://x.com/trq212/status/2033949937936085378) |  |
| C306 | ali (@ali_taha) | 6.6M views, 30k bookmarks, 1 Articles logged | [22580: From GPT2 to Kimi3, Explained](https://x.com/ali_taha/status/2081762065392541951) |  |
| C304 | jack (@jack) | 6.5M views, 24k bookmarks, 1 Articles logged | [From Hierarchy to Intelligence](https://x.com/jack/status/2039003879841362278) |  |
| C278 | ClaudeDevs (@ClaudeDevs) | 6.3M views, 38k bookmarks, 1 Articles logged | [Getting started with loops ](https://x.com/ClaudeDevs/status/2074208949205881033) |  |
| C253 | Mitchell (@MitcheIl) | 5.6M views, 23k bookmarks, 2 Articles logged | [I Made My Client $3M Using Claude Code](https://x.com/MitcheIl/status/2036098438908293349) |  |
| C305 | vivek (@itsreallyvivek) | 5.6M views, 30k bookmarks, 1 Articles logged | [how to be good at research](https://x.com/itsreallyvivek/status/2064686372737454155) |  |
| C286 | Mr. Buzzoni (@Mr_Buzzoni) | 4.8M views, 20k bookmarks, 1 Articles logged | [Top 67 Claude Skills That Turn a $20 Subscription Into a Full Dev Team](https://x.com/Mr_Buzzoni/status/2044317956893471081) |  |
| C285 | Mnimiy (@Mnilax) | 4.6M views, 24k bookmarks, 1 Articles logged | [Karpathy's 4 CLAUDE.md rules cut Claude mistakes from 41% to 11%. Afte](https://x.com/Mnilax/status/2053116311132155938) |  |
| C312 | X Freeze (@XFreeze) | 4.3M views, 3,546 bookmarks, 1 Articles logged | [Grok Build will rewrite how you use your laptop -A practical guide to ](https://x.com/XFreeze/status/2084975853272801623) |  |
| C301 | Avid (@Av1dlive) | 4.2M views, 10k bookmarks, 1 Articles logged | [AI Agent Stack Everyone Must Use in 2026 (Builder’s Guide)](https://x.com/Av1dlive/status/2044453102703841645) |  |
| C307 | Phil Chen (@philhchen) | 3.4M views, 19k bookmarks, 1 Articles logged | [Career advice in the age of AI ](https://x.com/philhchen/status/2072793818945167475) |  |
| C263 | Noisy (@noisyb0y1) | 3.4M views, 8,862 bookmarks, 2 Articles logged | [Google engineer automated 80% of his work with Claude Code. here's the](https://x.com/noisyb0y1/status/2043609541477044439) |  |
| C296 | msclz (@mscIzzz) | 3.3M views, 26k bookmarks, 1 Articles logged | [Learn Anything So Fast People Think You’re Cheating](https://x.com/mscIzzz/status/2127138717294883261) |  |
| C248 | Hussain Ibarra (@HussainIbarra) | 3.0M views, 21k bookmarks, 1 Articles logged | [How smart people will succeed in the next 10 years (do this to stay re](https://x.com/HussainIbarra/status/2127428280307646572) |  |
| C313 | Julien Bek (@JulienBek) | 3.0M views, 13k bookmarks, 1 Articles logged | [Services: The New Software](https://x.com/JulienBek/status/2029680516568600933) |  |
| C272 | Ali Ansari (@aliansarinik) | 2.9M views, 13k bookmarks, 1 Articles logged | [human data will be a $1 trillion/year market](https://x.com/aliansarinik/status/2009347948816335031) |  |
| C244 | Tuan Le (@tuanle) | 2.8M views, 37k bookmarks, 3 Articles logged | [A Masterclass On The Psychology Behind Addictive Storytelling](https://x.com/tuanle/status/2127094045239566601) |  |
| C239 | Daniel Ch (@chddaniel) | 2.8M views, 3,115 bookmarks, 1 Articles logged | [I gave my Grok Bot 3 X accounts. It got us 69.8M impressions. (full gu](https://x.com/chddaniel/status/2091903435243200640) |  |
| C257 | Brad Groux (@BradGroux) | 2.7M views, 551 bookmarks, 1 Articles logged | [Codex-maxxing: treating Codex like an operating loop](https://x.com/BradGroux/status/2065938280508432788) |  |
| C284 | Alvaro Cintas (@dr_cintas) | 2.6M views, 23k bookmarks, 2 Articles logged | [How to Run Claude Code Locally (100% Free & Fully Private)](https://x.com/dr_cintas/status/2014380662300533180) |  |
| C271 | George Sivulka (@gsivulka) | 2.4M views, 4,585 bookmarks, 1 Articles logged | [You just hired a million bad employees.](https://x.com/gsivulka/status/2077070925154161101) |  |
| C256 | Fraser Cottrell / Ad Creative For Meta & TikTok (@sourfraser) | 2.1M views, 14k bookmarks, 1 Articles logged | [Claude + Obsidian = A true AI employee](https://x.com/sourfraser/status/2035454870204100810) |  |
| C308 | Qwerty  (最棒小鼠) (@qwerty_ytrevvq) | 2.0M views, 17k bookmarks, 1 Articles logged | [1000+ Free APIs That Will Replace Your Paid Subscriptions](https://x.com/qwerty_ytrevvq/status/2031374592673972225) |  |
| C292 | Mau Baron (@maubaron) | 2.0M views, 18k bookmarks, 2 Articles logged | [This is how I scaled my mobile app to $25k+/month (The Complete Guide)](https://x.com/maubaron/status/2027551137768083619) |  |
| C295 | shmidt (@shmidtqq) | 1.9M views, 5,466 bookmarks, 3 Articles logged | [FREE CLAUDE CODE + GEMINI + CHAT GPT](https://x.com/shmidtqq/status/2042655558516302143) |  |
| C273 | Miles Deutscher (@milesdeutscher) | 1.9M views, 7,610 bookmarks, 3 Articles logged | [How to Automate Your Life With Claude (Full System)](https://x.com/milesdeutscher/status/2085736739973533708) |  |
| C275 | beamnxw ./ (@beamnxw) | 1.9M views, 9,185 bookmarks, 1 Articles logged | [Agent Harness Engineering vs. Loop Engineering vs. Graph Engineering](https://x.com/beamnxw/status/2081022966645535079) |  |
| C309 | Peter Pang (@intuitiveml) | 1.9M views, 9,977 bookmarks, 2 Articles logged | [Why Your “AI-First” Strategy Is Probably Wrong  ](https://x.com/intuitiveml/status/2043545596699750791) |  |
| C310 | Yarchi (@undefinedKi) | 1.8M views, 3,566 bookmarks, 1 Articles logged | [How to Turn Claude Into a Full Team of Office Workers. One Repo Does A](https://x.com/undefinedKi/status/2063601125270454593) |  |
| C290 | Discover (@0x_Discover) | 1.8M views, 1,794 bookmarks, 1 Articles logged | [How to Make Money with OpenClaw: The Complete Guide](https://x.com/0x_Discover/status/2031665927259885808) |  |
| C262 | Finn (@finnardley) | 1.7M views, 6,000 bookmarks, 1 Articles logged | [How to Make Top 1% 3D Animations With Claude + Blender (50+ Free Promp](https://x.com/finnardley/status/2129835160669446371) |  |
| C265 | matt palmer (@mattyp) | 1.5M views, 7,705 bookmarks, 1 Articles logged | [Intro to Grok Bot](https://x.com/mattyp/status/2087252657589412119) |  |
| C287 | MIKE (@mikenevermiss) | 1.5M views, 3,540 bookmarks, 1 Articles logged | [How to Run a One Person Company with Claude](https://x.com/mikenevermiss/status/2069657093200609686) |  |
| C294 | Marc Lou (@marclou) | 1.5M views, 14k bookmarks, 1 Articles logged | [32 Principles of a Viral Product](https://x.com/marclou/status/2065385672991752210) |  |
| C250 | Dhravya Shah (@DhravyaShah) | 1.3M views, 4,136 bookmarks, 1 Articles logged | [how i rebuilt our landing page in 4 hrs with Claude](https://x.com/DhravyaShah/status/2044249709326573594) |  |
| C254 | Alex (@alexxgrowth) | 1.3M views, 4,996 bookmarks, 1 Articles logged | [how to get 300 million views for your app in 30 days](https://x.com/alexxgrowth/status/2068352338268750162) |  |
| C302 | Jason Chen (@JasonCSJason) | 1.2M views, 341 bookmarks, 1 Articles logged | [We replaced the retention team with MyClaw agents](https://x.com/JasonCSJason/status/2125926663175467470) |  |
| C274 | Carlos E. Perez (@IntuitMachine) | 1.2M views, 8,871 bookmarks, 1 Articles logged | [From Loop Engineering to Graph Engineering?](https://x.com/IntuitMachine/status/2078419526354378975) |  |
| C314 | Recursive (@Recursive_SI) | 1.2M views, 716 bookmarks, 1 Articles logged | [First Steps Toward Automated AI Research](https://x.com/Recursive_SI/status/2064980090702962699) |  |
| C300 | Aakash Gupta (@aakashgupta) | 1.1M views, 12k bookmarks, 1 Articles logged | [I Applied to 500 Jobs. Got Zero Interviews. Then I Tried This. Everyth](https://x.com/aakashgupta/status/2012311340803916113) |  |
| C268 | phed (@PhedEU) | 1.1M views, 7,331 bookmarks, 2 Articles logged | [How to (actually) get rich on YouTube](https://x.com/PhedEU/status/2012982482522497225) |  |
| C238 | Adrianna Lakatos (@adriannalakatos) | 1.1M views, 11k bookmarks, 1 Articles logged | [The Cold Outreach Bible ](https://x.com/adriannalakatos/status/2042490448766525532) |  |
| C227 | vas (@vasuman) | 1.0M views, 9,505 bookmarks, 2 Articles logged | [100x a business with ai](https://x.com/vasuman/status/2010473638110363839) |  |
| C055 | Dan Rosenthal (@dan__rosenthal) | 43k views, 1,141 bookmarks, 7 Articles logged | [COMPLETE guide to building service-as-a-software: the 2026 AI-native a](https://x.com/dan__rosenthal/status/2065794144824377665) | yes |
| C054 | Fivos Aresti (@fivosaresti) | 6,454 views, 154 bookmarks, 2 Articles logged | [GTM Engineering: 6 Workflows to Master in 2026](https://x.com/fivosaresti/status/2074120801423433774) | yes |

### LinkedIn, by best likes (60)

| Id | Creator | Reach number | Best item | Earlier list |
|---|---|---|---|---|
| C194 | Sundar Pichai  | 30k likes, 0 followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7526706565035372544) |  |
| C147 | Chris Donnelly | 23k likes, 1.3M followers, 18 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7520830848170991616) |  |
| C187 | Brigette Hyacinth | 18k likes, 0 followers, 8 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7508168601837797377) |  |
| C200 | Satya Nadella | 16k likes, 0 followers, 5 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7513664726296354817) |  |
| C183 | Yamini Rangan | 9,300 likes, 185k followers, 3 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7526646984544243713) |  |
| C176 | Tobi Oluwole | 8,700 likes, 397k followers, 7 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7531371936040472576) |  |
| C068 | Justin Welsh | 8,300 likes, 900k followers, 89 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7504143803625218049) | yes |
| C216 | Yann LeCun | 7,600 likes, 0 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7512137592616677378) |  |
| C191 | Jenny Stojkovic | 7,500 likes, 164k followers, 5 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7526687740923584512) |  |
| C145 | Eric Partaker | 6,900 likes, 20k followers, 23 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7514293718640889858) |  |
| C211 | Scott Duncan | 6,900 likes, 11k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7525923190502612992) |  |
| C108 | Ankur Warikoo | 6,200 likes, 2.6M followers, 14 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7507287444099350528) |  |
| C215 | Raj Shamani | 5,800 likes, 0 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7504055251394736128) |  |
| C149 | Nick Valiotti | 5,300 likes, 20k followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7524437684388577280) |  |
| C182 | Esco Obong | 5,100 likes, 31k followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7525889506940690432) |  |
| C125 | Melissa Grabiner | 5,000 likes, 74k followers, 10 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7508254588093915136) |  |
| C167 | Lara Acosta | 4,600 likes, 363k followers, 6 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7510654056638332930) |  |
| C198 | Daniel Murray | 4,400 likes, 159k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7521191884279435264) |  |
| C205 | Rachel Mitchell | 4,300 likes, 0 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7529416731388342272) |  |
| C209 | Kenneth Karl Parkja | 4,300 likes, 1,800 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7521499590496284672) |  |
| C220 | Dharmesh Shah | 4,200 likes, 0 followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7526644649525096453) |  |
| C196 | Jess Ramos⚡️ | 4,100 likes, 296k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7519030045684695040) |  |
| C199 | Alex Lieberman | 4,100 likes, 130k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7530768404731936768) |  |
| C208 | Rtn.Girish R | 4,100 likes, 21k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7509172510207246336) |  |
| C218 | Sara Mauskopf | 4,000 likes, 16k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7516157490401574912) |  |
| C074 | Alex Hormozi | 3,900 likes, 1.0M followers, 6 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7525965667976585216) | yes |
| C175 | Anton Martyniuk | 3,800 likes, 118k followers, 11 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7509914975440678912) |  |
| C129 | Josh Braun | 3,700 likes, 174k followers, 9 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7524099325937942529) |  |
| C190 | Fabio Moioli | 3,700 likes, 148k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7515738233964666880) |  |
| C201 | Alex Wang | 3,700 likes, 0 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7513876766197780480) |  |
| C197 | Iman Gadzhi | 3,400 likes, 41k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7515459494076780544) |  |
| C206 | Katie Burke | 3,400 likes, 53k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7513238469289177088) |  |
| C185 | Harshit Srivastava  | 3,300 likes, 107k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7526833930172534785) |  |
| C203 | Daniel Poll | 3,300 likes, 8,900 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7515675506717904898) |  |
| C184 | Murat Aydin | 3,200 likes, 12k followers, 4 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7527434917744390144) |  |
| C121 | Jasmin Alić | 3,100 likes, 378k followers, 23 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7510284574065672192) |  |
| C192 | Harish kumar | 3,100 likes, 0 followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7518670062161903618) |  |
| C189 | Ronnie Kinsey | 2,900 likes, 257k followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7513570325775687680) |  |
| C202 | Dan Go | 2,800 likes, 0 followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7509582786568200192) |  |
| C143 | Andrea Petrone | 2,700 likes, 191k followers, 3 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7533870223406432257) |  |
| C210 | Nicole Segura | 2,700 likes, 7,500 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7534266095604563968) |  |
| C214 | Ron Mueller | 2,700 likes, 4,800 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7533504064198950912) |  |
| C207 | Gavin Mooney | 2,500 likes, 55k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7519257139954229250) |  |
| C219 | Michael Grollmus | 2,500 likes, 51k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7523483767227842560) |  |
| C188 | Roshan Gupta | 2,400 likes, 12k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7528864559441309696) |  |
| C193 | Paweł Huryn | 2,400 likes, 231k followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7534337281491439618) |  |
| C195 | Carly Taylor, M.Sc. | 2,400 likes, 182k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7505757327103283200) |  |
| C204 | Jared Kleinert | 2,400 likes, 64k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7520841460598951937) |  |
| C213 | Kevin L. Brown | 2,400 likes, 14k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7522923767812194304) |  |
| C186 | Alexis Bertholf ✨ | 2,300 likes, 16k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7530280091365449728) |  |
| C212 | Steven Bartlett | 2,300 likes, 0 followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7510231080336171008) |  |
| C221 | Nicolas Schmitz | 2,300 likes, 60k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7515025940431929344) |  |
| C091 | Ethan Mollick | 2,200 likes, 16k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7505003148302794752) | yes |
| C099 | Shan Hanif | 2,200 likes, 51k followers, 4 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7512772571868725248) |  |
| C102 | Amelia Sordell | 2,200 likes, 271k followers, 3 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7533900307240620032) |  |
| C131 | Tyler Denk 🐝 | 2,200 likes, 65k followers, 6 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7529554228525199361) |  |
| C217 | Lukas Ziegler | 2,200 likes, 232k followers, 1 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7522199443392315392) |  |
| C128 | Stephanie Brown | 2,100 likes, 110k followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7526268074098884609) |  |
| C132 | Jen Allen-Knuth | 2,100 likes, 104k followers, 6 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7529584942784180224) |  |
| C181 | Hanna Larsson | 2,100 likes, 277k followers, 2 posts logged | [post](https://www.linkedin.com/feed/update/urn:li:activity:7515370662652334080) |  |

### Substack top publications, by best post likes (46)

| Id | Creator | Reach number | Best item | Earlier list |
|---|---|---|---|---|
| C376 | Modern Freedom | 50k likes, 12 posts at 500 or more | [post](https://timdenning.substack.com/p/once-you-understand-neuroplasticity) |  |
| C405 | Uncharted Territories | 30k likes, 7 posts at 500 or more | [post](https://unchartedterritories.tomaspueyo.com/p/mountains) |  |
| C410 | The Drey Dossier | 25k likes, 12 posts at 500 or more | [post](https://thedreydossier.substack.com/p/trump-isnt-building-a-ballroom) |  |
| C386 | Better You | 19k likes, 12 posts at 500 or more | [post](https://betteryounotes.substack.com/p/if-youre-in-20s-you-need-to-read) |  |
| C389 | Things you'll learn the hard way (but wish you didn't) | 13k likes, 3 posts at 500 or more | [post](https://laylool.substack.com/p/abundance-is-a-discipline-not-a-desire) |  |
| C407 | Joe's Journal | 12k likes, 12 posts at 500 or more | [post](https://journal.hitrecord.org/p/protecting-kids-from-amoral-ai) |  |
| C377 | Derek Thompson | 5,523 likes, 12 posts at 500 or more | [post](https://www.derekthompson.org/p/the-25-most-interesting-ideas-ive) |  |
| C371 | On Substack | 4,025 likes, 12 posts at 500 or more | [post](https://on.substack.com/p/a-ceo-tried-to-bully-a-journalist) |  |
| C406 | Dwarkesh Podcast | 3,968 likes, 9 posts at 500 or more | [post](https://www.dwarkesh.com/p/openai-huggingface) |  |
| C381 | Lazy Millionaire | 3,792 likes, 6 posts at 500 or more | [post](https://lazymillionaireofficial.substack.com/p/how-i-made-60k-on-substack-in-2-months) |  |
| C393 | ByteByteGo Newsletter | 3,601 likes, 6 posts at 500 or more | [post](https://blog.bytebytego.com/p/free-system-design-pdf-158-pages) |  |
| C384 | Platypus Economics | 3,213 likes, 7 posts at 500 or more | [post](https://newsletter.platypuseconomics.com/p/trump-officials-accidentally-revealed) |  |
| C379 | Feed Me | 3,132 likes, 2 posts at 500 or more | [post](https://www.readfeedme.com/p/the-machine-in-the-garden) |  |
| C373 | Noahpinion | 2,436 likes, 12 posts at 500 or more | [post](https://www.noahpinion.blog/p/no-you-are-not-on-indigenous-land) |  |
| C413 | Deep Learning Weekly | 2,368 likes, 2 posts at 500 or more | [post](https://www.deeplearningweekly.com/p/open-source-deep-learning-curriculum) |  |
| C091 | Ethan Mollick | 2,219 likes, 12 posts at 500 or more | [post](https://www.oneusefulthing.org/p/what-it-feels-like-to-work-with-mythos) | yes |
| C378 | BIG by Matt Stoller | 2,125 likes, 6 posts at 500 or more | [post](https://www.thebignewsletter.com/p/an-assassin-showed-just-how-angry) |  |
| C396 | Sabrina Ramonov 🍄 | 1,951 likes, 7 posts at 500 or more | [post](https://www.sabrina.dev/p/9-ai-businesses-will-make-you-1-million-zero-employees) |  |
| C400 | The AI Corner | 1,925 likes, 2 posts at 500 or more | [post](https://www.the-ai-corner.com/p/claude-best-practices-power-user-guide-2026) |  |
| C372 | Prof G Media | 1,764 likes, 8 posts at 500 or more | [post](https://www.profgmedia.com/p/replay-how-trump-changed-the-rules) |  |
| C391 | Underpriced Actions | 1,746 likes, 3 posts at 500 or more | [post](https://garyvee.substack.com/p/social-media-is-dead-interest-media) |  |
| C401 | Marcus on AI | 1,453 likes, 11 posts at 500 or more | [post](https://garymarcus.substack.com/p/a-knockout-blow-for-llms) |  |
| C090 | Lenny Rachitsky | 1,434 likes, 10 posts at 500 or more | [post](https://www.lennysnewsletter.com/p/how-to-turn-your-ai-into-a-world) | yes |
| C380 | Link in Bio | 1,307 likes, 3 posts at 500 or more | [post](https://www.linkinbio.news/p/how-to-move-from-social-marketing) |  |
| C394 | The Pragmatic Engineer | 1,228 likes, 8 posts at 500 or more | [post](https://newsletter.pragmaticengineer.com/p/why-is-meta-destroying-its-engineering) |  |
| C395 | Pirate Wires | 1,105 likes, 2 posts at 500 or more | [post](https://piratewires.substack.com/p/inside-the-sydney-sweeney-gq-interview) |  |
| C375 | Not Boring by Packy McCormick | 1,090 likes, 2 posts at 500 or more | [post](https://www.notboring.co/p/the-electric-slide) |  |
| C390 | WorkshopBank | 1,090 likes, 2 posts at 500 or more | [post](https://workshopbank.substack.com/p/stop-opening-workshops-with-icebreakers) |  |
| C398 | Metatrends | 1,049 likes, 2 posts at 500 or more | [post](https://metatrends.substack.com/p/humanity-is-about-to-fork) |  |
| C412 | User Mag | 974 likes, 3 posts at 500 or more | [post](https://www.usermag.co/p/freeourfeeds-a-30m-plan-to-take-back-social-media-from-billionaires) |  |
| C414 | Elena's Growth Scoop | 923 likes, 4 posts at 500 or more | [post](https://www.elenaverna.com/p/ic-work-is-the-new-career-flex) |  |
| C397 | a16z | 910 likes, 5 posts at 500 or more | [post](https://www.a16z.news/p/spacex-and-the-sentient-sun) |  |
| C402 | Nate’s Substack | 878 likes, 2 posts at 500 or more | [post](https://natesnewsletter.substack.com/p/every-ai-you-use-forgets-you-heres) |  |
| C388 | Because of Marketing | 874 likes, 2 posts at 500 or more | [post](https://becauseofmarketing.substack.com/p/how-ai-is-impacting-the-marketing) |  |
| C392 | The Profile | 870 likes, 2 posts at 500 or more | [post](https://www.readtheprofile.com/p/how-to-become-more-likable-charismatic) |  |
| C403 | Exponential View | 830 likes, 2 posts at 500 or more | [post](https://www.exponentialview.co/p/happy-2021) |  |
| C404 | Cryptonite Weekly Rap | 818 likes, 4 posts at 500 or more | [post](https://cryptoniteventures.substack.com/p/0g-labs-the-ai-crypto-fusion-poster) |  |
| C399 | The System Design Newsletter | 774 likes, 5 posts at 500 or more | [post](https://newsletter.systemdesign.one/p/whatsapp-engineering) |  |
| C382 | Next Big App | 768 likes, 5 posts at 500 or more | [post](https://join.nextbig.app/p/the-death-of-the-role-why-workflows) |  |
| C409 | Artificial Corner | 768 likes, 2 posts at 500 or more | [post](https://artificialcorner.com/p/claude-skills) |  |
| C411 | Construction Physics | 758 likes, 4 posts at 500 or more | [post](https://www.construction-physics.com/p/how-an-oil-refinery-works) |  |
| C387 | Weekend Briefing | 709 likes, 5 posts at 500 or more | [post](https://www.weekendbriefing.com/p/weekend-briefing-no-493) |  |
| C374 | Money with Katie | 652 likes, 4 posts at 500 or more | [post](https://www.katiegattitassin.com/p/youre-priced-out-of-looksmaxxing) |  |
| C385 | Marketing Ideas | 625 likes, 2 posts at 500 or more | [post](https://www.marketingideas.com/p/full-list) |  |
| C408 | Insights by KP | 619 likes, 3 posts at 500 or more | [post](https://insightsbykp.substack.com/p/a-room-full-of-people-who-arent-on) |  |
| C383 | The Generalist | 614 likes, 2 posts at 500 or more | [post](https://www.generalist.com/p/founders-fund-1) |  |

## 5. Earlier lists (job hunt and named creators)

Verdicts are the earlier ones (follow list 2026-11-18, judged.yaml, creators.yaml, algorithm note 2026-12-09). Not re-judged here. Lists: F follow list, J judged, C creators.yaml, A algorithm note.

99 rows. Handles are blank unless an earlier source or a log gave them; none were verified.

| Id | Name | Platforms | Earlier verdict | Lists | Note | Seen again in logs |
|---|---|---|---|---|---|---|
| C001 | Eric Nowoslawski (@ENowoslawski) | x/linkedin/youtube | follow, passes bar | F1 J C A | Growth Engine X; 30 Claude Code skills; also on GTME Pulse cross-list |  |
| C002 | Alex Lindahl (@gtm_engineer) | x/linkedin/substack | follow, passes bar | F2 J C A | Clay; runs newsletter, daily X and LinkedIn; model for Rahul's own plan |  |
| C003 | Guillaume Cabane | linkedin/podcast | follow, passes bar | F3 J C | HyperGrowth Partners; GTM Engineer School podcast |  |
| C004 | Michel Lieben (@MichLieben) | linkedin/x | follow, passes bar (DEC-072 line) | F4 J C | ColdIQ founder | yes |
| C005 | Alex Vacca (@itsalexvacca) | linkedin/x | follow, passes bar (DEC-072 line) | F4 J C A | ColdIQ co-founder; LinkedIn audience about 58,800 per third party | yes |
| C006 | Jai Toor (@jai__toor) | x | follow, borderline | F5 J C A | Deepline; monthly role thread |  |
| C007 | Ivan Falco | linkedin | maybe, borderline | F6 J C | Frontal; Claude Code governance framework |  |
| C008 | Jared Waxman | substack | follow as feed, teacher | F7 C A | GTM Engineer School and Pulse; named in cross-list |  |
| C009 | Matteo Tittarelli | substack | follow as feed, teacher | F7 C A | GTM Engineer School and Pulse; named in cross-list |  |
| C010 | Justin Powell | web | follow | F8 | RevOps Roles; salary data |  |
| C011 | Brendan J Short (@brendanjshort) | substack/x | wait, test first | F9 A | The Signal; claims 11k+ subscribers |  |
| C012 | Joe Rhew | substack | follow | F10 A | The Shortlist; run by GTM Engineer Search |  |
| C013 | Jesse Ouellette | web | maybe, vendor library | F C J | LeadMagic; 206 skill library |  |
| C014 | Patrick Spychalski | web | unjudged | F C | The Kiln; page did not load |  |
| C015 | Stefanos Karakasis | web | backup source | F | GTM Jobs |  |
| C016 | Koen Stam | linkedin | dropped, fails bar | F J C | GTM Craft; sales leadership |  |
| C017 | Esme Fong | github | dropped as follow, model for Rahul's portfolio | F J C | runnable skills, no-send gate |  |
| C018 | Kyle Poyar | substack/linkedin | dropped, not GTM engineering | F | Growth Unhinged | yes |
| C019 | Jeff Ignacio | substack | unjudged | F C | RevOps Impact |  |
| C020 | Outbound Alchemist | substack | dropped, no evidence seen | F | draft pick only |  |
| C021 | Elric Legloire | substack | dropped, no evidence seen | F | Outbound Kitchen |  |
| C022 | Jasper Vanu | substack | dropped, no evidence seen | F | Founder's GTM |  |
| C023 | Jay Hou | substack | dropped, no evidence seen | F | GTM Engineer experiments; address conflict with Adelstein unresolved |  |
| C024 | Noemie Jacquemin | linkedin | dropped as curator, worth following for hiring leads | F | job curator |  |
| C025 | Maja Voje | linkedin/substack | kept, strategy | C A | GTM Strategist; 36k+ per LinkedIn list |  |
| C026 | Noah Adelstein | substack | near miss | C A | GTM Engineer roundup; Manny Adelstein also named |  |
| C027 | Manny Adelstein | substack | near miss | C A | listed with Noah |  |
| C028 | Elias Stråvik | github | near miss | C | repo author |  |
| C029 | Brandon Charleston | youtube | near miss | C | cited by Spychalski |  |
| C030 | Saurav Gupta | podcast | near miss | C | The GTM Engineer Podcast, SalesRobot |  |
| C031 | Neeraj Kumar | web | near miss | C | gtminds.io, 50+ Clay deployments self claim |  |
| C032 | Lennart Kornblum | podcast | near miss | C | Moss; cut BDR research time 50 percent, cited |  |
| C033 | Christian Plascencia | beehiiv | near miss | C | 10 million sends post |  |
| C034 | Gary Yau Chan | web | near miss | C | growthwithgary.com |  |
| C035 | Andy Mowat | substack | near miss | C | GTM Council |  |
| C036 | Thibault Garcia | web | near miss | C | Reachly |  |
| C037 | Liam Weedon | web | near miss | C | gtmlayer.com |  |
| C038 | Wesley Hoang | podcast | near miss | C | Cymate agency |  |
| C039 | Derek Skaletsky | medium | near miss | C | PQL matrix |  |
| C040 | Jacob Dietle | podcast | near miss | C | context engineering for GTM |  |
| C041 | Zarif | github | near miss | C | gtm-skills repo |  |
| C042 | Faiz Sayyad | github | near miss | C | gtm-outreach-skills repo |  |
| C043 | Kellen Casebeer | linkedin | named in GTME Pulse cross-list | A | sells programmes too |  |
| C044 | Alex Choi | linkedin | named in GTME Pulse cross-list | A |  |  |
| C045 | Adam Robinson | linkedin | named in GTME Pulse cross-list | A |  |  |
| C046 | Nico Druelle | linkedin | named in GTME Pulse cross-list | A |  |  |
| C047 | Nathan Lippi | linkedin | named in GTME Pulse cross-list | A |  |  |
| C048 | Jorge Macias | linkedin | named in GTME Pulse cross-list | A |  |  |
| C049 | Jordan Crawford | substack | named, unjudged | A | On the Edge, 5k+ claimed |  |
| C050 | Retttx (@retttx) | x | named, unjudged | A | helped build Clay GTM engineering |  |
| C051 | Benyamin Holley (@BenyaminHolley) | x | named, unjudged | A |  |  |
| C052 | Ido Gold (@idogoldd) | x | named, unjudged | A |  |  |
| C053 | Schoeny (@schoeny) | x | named, unjudged | A |  |  |
| C054 | Fivos Aresti (@fivosaresti) | x | named, unjudged | A |  | yes |
| C055 | Dan Rosenthal (@dan__rosenthal) | x | named, unjudged | A |  | yes |
| C056 | Nathan Clark (@nathanclark) | x | named, unjudged | A |  |  |
| C057 | Florin Tatulea (@FlorinTatulea) | x | named, unjudged | A |  |  |
| C058 | Nick Konsta (@Nickkonsta) | x | named, unjudged | A |  |  |
| C059 | Chris (coldemailchris) (@coldemailchris) | x | named, unjudged | A |  | yes |
| C060 | Breto (@breto) | x | named, unjudged | A |  |  |
| C061 | Topline | substack | named, unjudged | A | 138k+ claimed; sales and RevOps |  |
| C062 | Prospecting from the Trenches | substack | named, unjudged | A | 12k+ claimed |  |
| C063 | GTMnow | substack | skipped as not GTM engineering | A F | 59k+ claimed |  |
| C064 | April Dunford | substack | named, unjudged | A | Positioning, 44k+ claimed |  |
| C065 | MKT1 | substack | named, unjudged | A | 86k+ claimed |  |
| C066 | Full-Funnel B2B Marketing | substack | named, unjudged | A | 27k+ claimed |  |
| C067 | Sahil Bloom (@SahilBloom) | x | format model | A | 1.2M followers; named frameworks | yes |
| C068 | Justin Welsh | linkedin/x | format model | A | repeatable packaging | yes |
| C069 | Amanda Natividad | x | format model | A | zero-click content |  |
| C070 | Harry Dry | x | format model | A | Marketing Examples |  |
| C071 | Julian Shapiro | x | format model | A | writing craft |  |
| C072 | Dickie Bush (@dickiebush) | x | format model | A | Ship 30 for 30 | yes |
| C073 | Katelyn Bourgoin | x | format model | A | Why We Buy |  |
| C074 | Alex Hormozi | x/linkedin | format model | A |  | yes |
| C075 | James Clear | x | format model | A |  |  |
| C076 | Codie Sanchez | x/linkedin | format model | A |  |  |
| C077 | Greg Isenberg (@gregisenberg) | x/linkedin | format model | A |  | yes |
| C078 | Levelsio | x | format model | A |  |  |
| C079 | Ben Lang | x | format model, AI niche | A | Next Play |  |
| C080 | Arpit Bhayani | x | format model, AI niche | A |  |  |
| C081 | Sarah Fay | substack | seller and teacher of writers | A | Substack Writers at Work |  |
| C082 | Wes Pearce | substack | format model | A | Escape the Cubicle; 100+ viral Notes study |  |
| C083 | Jari Roomer | substack | format model | A | Write Build Scale |  |
| C084 | Sinem Günel | substack | format model | A | Write Build Scale |  |
| C085 | Philip Hofmacher | substack | format model | A | Write Build Scale |  |
| C086 | Orel Zilberman | substack | format model | A | Write Build Scale |  |
| C087 | Andrew Best | substack | format model | A |  |  |
| C088 | Tom Kuegler | substack | format model | A |  |  |
| C089 | Claire Diaz-Ortiz | substack | format model | A |  |  |
| C090 | Lenny Rachitsky | substack | format model, top business writer | A |  | yes |
| C091 | Ethan Mollick | substack/x/linkedin | AI reader | A | One Useful Thing, about 490k | yes |
| C092 | Ruben Hassid | substack/linkedin | AI reader | A | How to AI, about 805k claimed |  |
| C093 | Andrej Karpathy | x | AI reader | A | 4.4M on X |  |
| C094 | Matthew Berman | x | AI reader | A | Forward Future |  |
| C095 | Dan Koe (@thedankoe) | x | X Article model | A | Article passed 54k reposts | yes |
| C096 | JA Westenberg | x | X Article model | A | Assume Entropy 2.6M views |  |
| C102 | Amelia Sordell | linkedin |  |  | Marketing Services | yes |
| C104 | Matt Gray | linkedin |  |  | Technology, Information and Internet | yes |
| C303 | LIVE (Oliver Henry) | x |  |  |  | yes |

## 6. Limits and open items

- Substack segment-search publications are named by their web address because the search results carry no publication name. Some are founders' personal pages, some are course sellers; none were read beyond the one hit.
- LinkedIn rows have no profile link: the Taplio logs hold post links, not profile links. Followers are Taplio's rounded figure.
- X handles come from the search listing; the writer name field is sometimes wrong (for example a row named LIVE).
- A segment match for X Articles only means the search phrase returned the Article. Many top hits are general Claude tutorials, not about the pain, so topical fit is unchecked; read the title before trusting the tag.
- Handles and links for the earlier creators were never verified; I left blank every handle no source gave me.
- Segment tags for X come from my mapping of search phrases to segments (for example 'delegate delivery' to cannot take on more clients). A creator can carry several.
- The earlier search listed over 100 more names marked not yet judged (ColdIQ tech stack owners, 65 swan-gtm practitioners, Clay marketplace builders, podcast guests); they are not rows here because there is no evidence beyond the name. Source: `creators.yaml`, section not_yet_judged.
- Do founders with 10 or more clients read these creators? Not tested. This list shows who writes, not who is read by the buyer.
