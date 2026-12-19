import random,json
S='/tmp/claude-1000/s/847367341884/scratchpad'
P={}
P['desk']={
'list':"""OPENING: "This is my desk at the end of 2026. I've made some changes, so let me go through them, object by object."
ORDER: 1 desk top, 2 shelf, 3 laptop, 4 stand, 5 dock, 6 monitor and arm, 7 speakers and room treatment, 8 storage drives, 9 light bar and mats, 10 keyboard and mouse, 11 chair and footrest, 12 filming desk, 13 cables.
BETWEEN ITEMS: "Next up is the shelf." / "Moving over to the monitor." / "Then we've got the drives."
INSIDE AN ITEM: what it is, where bought, what it does, "I really like it."
ENDING: "So that's the desk setup. Very happy with where it's at. Subscribe, and I'll see you in the next one." """,
'decision':"""OPENING: "Some of this desk earned its money and some of it I wouldn't buy again. For each thing: keep, meh, or waste."
ORDER: space (desk top, shelf), speed (laptop, stand, dock, drives), seeing and hearing (monitor, arm, speakers, treatment, light), body (chair, footrest), filming desk, what did little, cables.
BETWEEN SECTIONS: "So that's room. Now the expensive part." / "All of that is useless if I can't see it." / "My back would like a word."
INSIDE AN ITEM: what problem it solves, whether it did, the verdict.
ENDING: "I promised you the one that did nothing. Here it is. If you have 100 dollars, spend it on space first. Which of yours would you keep? Next video is the filming desk." """}
P['gtm']={
'list':"""OPENING: "Here are my top 17 lessons from two years running a GTM engineering agency."
ORDER: 1 read B2B sales books, 2 spot inefficiency, 3 learn on demand, 4 join communities, 5 learn Clay first, 6 skip wrapper tools, 7 fix your LinkedIn, 8 get one practice client, 9 keep a swipe file, 10 one coding tool, 11 outreach tools, 12 learn it by hand, 13 certifications, 14 set expectations and ask four questions, 15 three career paths, 16 don't pay for tools, 17 give it a year.
BETWEEN ITEMS: "Tip number six." / "Now onto number seven."
INSIDE A TIP: the advice, why, an example from the agency.
ENDING: "I hope this gives you a clearer road map. Questions in the comments. Check out my free course, subscribe, like." """,
'decision':"""OPENING: "Four questions decide whether you can get hired as a GTM engineer. Answer them now. If you say no to two, you're not ready."
ORDER: gate 1 can you talk sales (lessons 1, 2, 9), gate 2 can you build (3, 4, 5, 10, 11, 12), gate 3 has it worked for anyone (7, 8, 16), gate 4 can they find and believe you (6, 13, 15), what it costs (14, 17), retake the four questions.
BETWEEN SECTIONS: "I know you came here for Clay. Here's why it isn't first." / "You can build. So can everyone who took the same course. Has it worked for anybody?"
INSIDE A SECTION: the question, the lessons that answer it, how you know you've passed.
ENDING: "Four questions again. Which one did you fail? That's Monday. Next video builds the thing for gate three." """}
random.seed(7);key={};out=[]
for t,(n,d) in enumerate(P.items(),1):
    ks=list(d);random.shuffle(ks);out.append(f'\n## Topic {t}\n')
    for i,k in enumerate(ks,1): key[f'{t}.{i}']=[n,k];out.append(f'### {t}.{i}\n{d[k]}\n')
open(f'{S}/blind/struct.md','w').write('\n'.join(out));json.dump(key,open(f'{S}/key/struct.json','w'))
