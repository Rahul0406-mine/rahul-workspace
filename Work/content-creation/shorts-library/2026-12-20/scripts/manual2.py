import json
def table(head, rows): return '<div class="lfscroll"><table><thead><tr>'+''.join('<th>%s</th>'%h for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>%s</td>'%c for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def panel(h, body, conf=None): return '<div class="panel"><h2>%s%s</h2>%s</div>'%(h, (' <span class="conf %s">%s</span>'%(conf,conf)) if conf else '', body)
def ul(items): return '<ul>'+''.join('<li>%s</li>'%x for x in items)+'</ul>'
def ol(items): return '<ol>'+''.join('<li>%s</li>'%x for x in items)+'</ol>'
FIXED=panel('Fixed section (Rahul decides)', '<p class="hint">This section is yours. Claude does not change it unless you ask.</p><p>Rule already on record: use these frames only for work you have actually done (from your content-creation rules).</p>')
TAGS=' Tags: <b>measured</b> is a number from a script, <b>seen</b> is read from frames or captions, <b>inferred</b> is our reading. No retention or viewer data. Updated 2026-12-20.</p>'
SRC_L='<p class="hint">From the long-form study (27 videos, 5 channels) and one long video per creator in the long-form component libraries.'+TAGS
SRC_S='<p class="hint">From the shorts study: 36 shorts from Greg Isenberg (16), Nate Herk (13), Nick Saraev (5) and Harry Long (2).'+TAGS
# ---------- long editing
EL='<h1>Long-form editing styles</h1>'+SRC_L+FIXED
EL+=panel('Pace and cuts', table(['Creator','Cuts per minute','Median shot','What it means'],[
 ['Nick Saraev (57 min tutorial)','2.99','3.53 s','His published videos cut every 0.7 to 0.8 s (26 to 45 a minute); the tutorial and final intro hold shots about 6 s. Two paces, never average them.'],
 ['Nate Herk (39 tricks)','9.93','5.3 s','Steady 8.8 to 11.8 a minute; his usage limit video opens at 15 in the first minute.'],
 ['Andres Vidoza','9.5 to 19.9','longest 30 to 46 s','Steady through all four quarters. The calm voice works because the picture keeps moving.'],
 ['NetworkChuck','10 to 26 first 30 s, then 1.5 to 11','-','Edit the opening hard, let demos run. Screen zooms are undercounted by the detector.'],
 ['Diandra Escobar','6.37','6.06 s','Face full frame 77% of the time.'],
 ['Harry Long','5.3','5.51 s','By stretch: opening 3, middle 5, late 1 (video 1).'],
 ['Greg Isenberg','5.05','5.1 s','60 s windows range 0 to 17, median 5.'],
 ['AI LABS (faceless)','2.5 to 7.8','-','Animation inside a shot is not counted, so the screen changes more than this.'],
 ['Tim Yakubson','2.3 to 5.7','-','Long quiet loading stretches are his weak spot.']])+
 '<p><b>Rules.</b> Cut hard at the start, then let real action run. Read the cut rate by section, never as one whole-video average (from the audit).</p>','measured')
EL+=panel('Shot mix', table(['Creator','Screen or text','Graphic','Face full','B-roll'],[
 ['Nick Saraev','67%','16%','11%','6%'],['Nate Herk','49%','10%','40%','2%'],['Greg Isenberg','44%','37%','16%','3%'],['Harry Long','10%','44%','27%','20%'],['Diandra Escobar','10%','6%','77%','7%']])+
 '<p>Screen recordings sit in a window frame with the face in a small framed box (NetworkChuck, Nick). AI LABS has no presenter: animated icons and cards for ideas, real screen recordings for actions, docs pages with the quoted words highlighted.</p>','measured')
EL+=panel('B-roll and what is on screen', ul([
 '<b>Show the noun as it is said.</b> AI LABS shows an 11 minute counter beside a 0 minute one on "11 minutes"; in the first 150 seconds of Vidoza\'s Mac video almost every frame shows the thing he is saying.',
 'Draw on results: circles and arrows on the output (NetworkChuck), a highlight on quoted docs lines (AI LABS).',
 'Never leave a loading bar silent (Tim\'s weak spot). NetworkChuck fills install waits with a ritual line ("while our VPS is brewing").',
 'On-screen text is a label of a few words, not a copy of the narration (AI LABS).',
 'Full-screen word cards for a new idea (NetworkChuck: "SYSTEM 1 MODELS").']),'seen')
EL+=panel('Captions', table(['Creator','Style'],[
 ['Nick Saraev','1 to 2 words, lower case, white bold sans, centred under the capture'],
 ['Diandra Escobar','White and cyan bold capitals over the face, 2 to 4 words, key word cyan'],
 ['Greg Isenberg','White bold sans lower left, last word dim then brightening'],
 ['Nate Herk','No word captions on sampled frames; big headline cards carry the text (inferred)'],
 ['Harry Long','A subtitle strip of whole phrases near the bottom (style not checked)']]),'seen')
EL+=panel('Colour, type and grounds', ul([
 'Nick: grain paper behind graphic cards, charcoal with an orange glow in published videos, blurred sage green behind screen windows.',
 'Diandra: dark teal grounds with a faint grid, cyan for key words and icons.',
 'Nate: near black is 53% of all pixels; cards in dark grey; coral or teal on the key phrase; cream docs page with a yellow highlighter.',
 'Greg: near white is 63% of the picture.',
 'Harry: dark blue to black radial gradient behind graphics.'])+'<p>Every font pairing and colour scheme can be tried in each creator\'s Style lab (Component libraries).</p>','measured')
EL+=panel('Transitions and camera', table(['Creator','Transitions','Zoom'],[
 ['Greg Isenberg','Podcast bumper, sponsor card, hard cut','1.1% of seconds'],
 ['Nate Herk','Hard cut face to screen, pill callout pops over the face, dissolve or push','2.2% of seconds'],
 ['Nick Saraev','Blur wipe between graphics, hard cut to full face','0.4% of seconds'],
 ['Harry Long','Solid blue wipe, cyan light bloom wipe, blur in from a dark opener','3.9% of seconds'],
 ['Diandra Escobar','Hard cut between face and graphic','10.3% of seconds, 128 punch-ins']]),'measured')
EL+=panel('Sound', ul(['Speech speed: Nate 257, Nick 251, Harry 203, Diandra 189, Greg 158 words a minute (component-library videos).','Long-form study channels: AI LABS 218 to 234, NetworkChuck 217 to 232, Tim 206 to 223, Jordan 191 to 209, Vidoza 165 to 169.','Music was not measured in the long-form study. We never name a song or an effect type.']),'measured')
EL+=panel('Edit checklist', '<p class="hint">Our reading of the above, not tested on viewers.</p>'+ol(['Cut hard at the start, then let demos run.','Screen share in a frame with the face in a small box; zoom or circle the result.','A label of a few words, not a copy of the narration.','Fill or cut every wait; never a silent loading bar.','Check your own cut rate by section, not as one average.']),'inferred')
# ---------- short editing
ES='<h1>Short-form editing styles</h1>'+SRC_S+FIXED
ES+=panel('Pace and cuts', table(['Creator','Cuts per minute','Median shot','What it means'],[
 ['Nate Herk (13)','median 25.3 (0 to 32.2)','2.19 s','Switches every 1 to 3 s between full card, card over face and full-face punch-in.'],
 ['Nick Saraev (5)','median 15.6 (9.5 to 25.8)','2.92 s','Hard cuts with a background colour swap; punch-in to full face at key lines.'],
 ['Greg Isenberg (16)','median 0 (0 to 30)','-','His 8 doodle videos have no hard cuts; the drawing carries the motion (in one measured video something changes about every 2 s).'],
 ['Harry Long (2)','2.7 to 3.3','about 11 s','Static desk shot plus slides.']])+
 '<p><b>Rule.</b> Nate, Nick and Greg keep the screen changing every few seconds, but it does not have to be a cut: a word build, a new card or a drawing step counts. Harry is the slow exception.</p>','measured')
ES+=panel('Layouts', table(['Creator','Template','Videos'],[
 ['Greg Isenberg','Doodle explainer: off-white paper, marker capitals, title fixed top, speaker box top right, drawing builds below, podcast footer','8'],
 ['Greg Isenberg','Serif motion graphics: cream or dark mint, serif captions with italic coloured key words, interface cards, strong zooms','6'],
 ['Greg Isenberg','Plain talking head: full-frame face, white caps in a translucent orange box','2'],
 ['Nate Herk','Fast card switching: document card, card over face in a rounded window, full-face punch-in','8'],
 ['Nate Herk','Head plus card: face top, white hook card, phrase captions mid chest, interface card below','2'],
 ['Nate Herk','Sponsor or explainer variants','3'],
 ['Nick Saraev','Graphic top, face bottom: grid paper that changes colour, title with handwritten accent, face in a rounded window','5'],
 ['Harry Long','Advent desk: day banner, door transition, mock LinkedIn posts, face in a circle','2']])+
 '<p>Shared: a flat designed background (paper, cream, grid) with the face in a box, not a room.</p>','seen')
ES+=panel('What is on screen', ul([
 '<b>Show the noun at the moment it is said.</b> The strongest shared habit: a drawing (Greg), an interface card (Nate), a demo clip (Nick), a mock post (Harry).',
 'Draw on details: a coral ring (Nate), a red hand-drawn circle (Greg), a fake cursor click ring (Nick).',
 'Numbers count up and key lines get a highlight sweep (Nate).']),'seen')
ES+=panel('Captions', table(['Creator','Style'],[
 ['Nate Herk','Word by word: current word white, past words grey; italic serif caps under cards with one coral keyword; bold sans over the face'],
 ['Nick Saraev','1 to 3 word white phrase on a dark pill, keyword boxed or filled from grey to solid'],
 ['Greg Isenberg','Doodle: no running captions, marker capitals typed with a highlighter swipe. Serif: italic coloured key words. Talking head: 2 to 4 caps in an orange box'],
 ['Harry Long','No running captions; banners and pills only']])+
 '<p><b>Rule:</b> 1 to 5 words, built word by word, in one fixed place, one key word in the accent colour.</p>','seen')
ES+=panel('Type, colour and emphasis', ul([
 '<b>One key word gets the colour:</b> highlighter swipe (Greg), italic serif or coloured block (Nate), blue box (Nick), gold banner (Harry).',
 '<b>Two type voices:</b> a heavy sans or marker for the line, a serif or handwritten accent for the key word.',
 '<b>A label that stays or returns:</b> Greg\'s question and footer, Nick\'s title, Harry\'s day banner.',
 'Fonts (closest matches): Greg Patrick Hand, Caveat, a Georgia-like serif; Nate Instrument Serif italic, Inter, Figtree, JetBrains Mono; Nick Poppins, Caveat, Inter Tight, Bricolage Grotesque; Harry Inter with a gold connected script.']),'seen')
ES+=panel('Transitions', table(['Creator','Transitions'],[
 ['Greg Isenberg','Carry-over: one object stays and slides into the next scene, the rest leaves; magnifier wipe; card collapses into the next drawing'],
 ['Nate Herk','Hard cuts between layouts, blur push-in on documents, card crossfades, forward camera moves through 3D scenes'],
 ['Nick Saraev','Hard cut with background colour swap, card flip, device shrinks into a card stack'],
 ['Harry Long','Calendar door splits into the date card, hard cut desk to slides']])+'<p>Each creator\'s short-form tab lists every transition with its timestamp.</p>','seen')
ES+=panel('Sound', table(['Creator','Loudness','Voice above other sound (median)','Sound rises on a cut'],[
 ['Nate Herk','-22 to -14 LUFS, median -14.4','8.0 dB','32 of 131'],['Nick Saraev','-14.4 to -14.1 LUFS','27.5 dB','4 of 18'],['Greg Isenberg','-19.3 to -10.5 LUFS, median -16.7','13.6 dB','11 of 73'],['Harry Long','about -25 LUFS','13.5 dB','0 of 0']])+
 ul(['Voice first everywhere. Where there is a sound bed it sits well under the voice.','Effects on cuts are not a habit: only a minority of sudden sound rises land on a cut.','No track names in any video\'s metadata. We never name a song or an effect type.']),'measured')
ES+=panel('Edit checklist', '<p class="hint">Our reading of the above, not tested on viewers.</p>'+ol(['Something changes every few seconds: a cut, a card or a word build.','The picture shows the noun as it is spoken.','Captions 1 to 5 words, one fixed place, one key word coloured.','Face in a box over a flat designed ground; punch in to full face for the key line and the ask.','Voice clearly on top; master near -14 LUFS like Nate and Nick.']),'inferred')
# ---------- long script
SL='<h1>Long-form script-writing styles</h1>'+SRC_L+FIXED
SL+=panel('The engine', '<p>A long video is one question with a chain of smaller ones. Length is fine while something is unanswered. A small loop every 1 to 3 minutes, always paid; each section ends by creating the next. Hold back the catch, but only a concrete one.</p>','inferred')
SL+=panel('Hooks: the first 30 to 45 seconds', '<p>Four jobs: what is wrong or possible, why you, proof, what you will get.</p>'+table(['Move','Creator','Line'],[
 ['Command or paradox','NetworkChuck','"You need to learn Git right now."'],['Famous thing, one problem','AI LABS','"OpenAI\'s SkyeDive is incredible, but there\'s one big problem"'],['Personal stakes','Andres Vidoza','"I\'ve been struggling, man."'],['Best line first','Jordan Pulmano','"first post for no one"'],['Demand he has seen','Tim Yakubson','"I keep on getting DMs about"']])+
 '<h3>What the opening tests showed (AI judges, no viewers)</h3>'+table(['Opening','Score of 100'],[
 ['Inside a moment: something visible happening, then the stakes','83.5 and 84.3'],['The finished result','78.9'],['Verdict first with a concrete catch','75.6'],['A list of tests or rules','63.0'],['Raw originals: greeting, subscribe ask, credentials, "in this video"','47.1']]),'seen')
SL+=panel('Structure sheet', table(['Block','Time','Write down'],[
 ['Cold open','0:00 to 0:15','the problem in one breath; show it'],['Contract','0:15 to 0:45','what you will test, what you got wrong or will reveal later'],['Why care','0:45 to 2:00','the cost of leaving it as is'],['Sections, 4 to 6','2 to 4 min each','viewer\'s question, try it, result, what broke'],['Midpoint','about half','the risky test or "my favourite part"'],['Honest turn','about 75%','where it fails, who should not use it'],['Verdict','last 1 to 2 min','answer the opening question in one line'],['Close','20 s','one question to viewers, next video']])+'<p>The Playbook tab has the open loops, re-hook lines and per-video notes behind this sheet.</p>','inferred')
SL+=panel('Voice and word choice', ul([
 '<b>Loose words, tight order:</b> thinking out loud on fixed beats. Vidoza uses about 6 to 7.5 filler words a minute and keeps self-corrections.',
 '<b>Viewer-voiced questions:</b> NetworkChuck asks them 1.3 to 2.7 times a minute, about double the others.',
 '<b>Proof:</b> "We tested it" with a number (AI LABS); a live result with a countdown (NetworkChuck).',
 '<b>Trust:</b> say the doubt, the mistake, the honest no: "Am I going to use this? No."',
 '<b>Rhythm:</b> a short sentence after a long one.'])+'<h3>Speed, words a minute</h3><p>AI LABS 218 to 234, NetworkChuck 217 to 232, Tim 206 to 223, Jordan 191 to 209, Vidoza 165 to 169.</p>','seen')
SL+=panel('Payoff and endings', ul(['End by answering the opening, then one ask and the next video.','Vidoza asks a viewer question and promises the next video; NetworkChuck gives something instead of only asking.','Do not end on "I guess we\'ll see", invite viewers to skip ahead, or open with credentials.']),'seen')
SL+=panel('Frame for Rahul (12 to 20 min)', '<p class="hint">Use only for work you have actually done.</p>'+ol(['Cold open on a moment from your own run, then the stakes.','Contract: what you will test and what you got wrong.','4 to 6 sections: question, try, result, what broke; a paid loop every 1 to 3 minutes.','Honest turn at about 75%.','Verdict that answers the opening; one ask; next video.'])+'<p>Speak from a card of 6 to 8 beats, not a full script.</p>','inferred')
# ---------- short script
SS='<h1>Short-form script-writing styles</h1>'+SRC_S+FIXED
SS+=panel('The engine', '<p>The first sentence carries the whole promise. Payoff early, steps in order, hinge lines that reopen attention ("Here\'s what you need to do instead", "So how does it work?"). Do not hold the catch to the end: reordered scripts lost on hold, 15.2 to 12.5 (AI judges).</p>','inferred')
SS+=panel('Hooks: the first 3 seconds', table(['Creator','Hook types (count)'],[
 ['Nate Herk (13)','own build or run 4, news or big name 3, "If you..." 3, "You can now..." 2, shared pain reversed 1'],
 ['Greg Isenberg (16)','names the idea 4, says something is wrong 4, promises an outcome 3, asks a question 2, other 3'],
 ['Nick Saraev (5)','a finished claim about something new or free 5 of 5; "just" plus an action 4; a borrowed big name 4'],
 ['Harry Long (2)','greeting and series name 2 of 2; the topic lands at about 10 seconds']])+
 '<p>Swap in a moment opening only when the original first line is weak: it helped Greg (73 to 76) and Harry (64 to 75) and hurt Nate (80 to 74) and Nick (77 to 72).</p>','seen')
SS+=panel('Structure by creator', table(['Creator','Shape'],[
 ['Greg Isenberg','Idea: name, pain or market, mechanism, price, how to sell it. Workflow: mistake or promise, then First, Next, Finally.'],
 ['Nate Herk','Result, pain, what I built, how it behaves, comment word. Or news, what really happened, what it means for you, fix or question.'],
 ['Nick Saraev','Claim, "It\'s called X", free, Normally (old way), With this (new way), demo or numbers, one limit, "just comment X".'],
 ['Harry Long','Greeting, day, tip, why it matters, how to do it, takeaway, see you tomorrow.']])+'<p>Each creator\'s short-form tab has the full copy study, the scored iterations and a script breakdown for every video.</p>','seen')
SS+=panel('Voice and word choice', ul([
 'Plain words and concrete nouns, "you" as subject. Jargon only as a tool name followed by what it does.',
 'Numbers persuade: pairs (3.5 s against 19 ms) and own results (61 of 100 jobs paid).',
 'One honest limit: "Setting it up takes a bit more than just downloading an app."',
 'Short declaratives; Nate starts the next step with "So" in 12 of 13 and says "just" in all 13.'])+'<h3>Speed, words a minute</h3><p>Nick 247 to 296, Nate 220 to 285, Harry 213 to 234, Greg 149 to 221.</p>','seen')
SS+=panel('Payoff and endings', ul(['The ending is one thing.','A comment keyword in 13 of 36 (Nick 5 of 5, Nate 8 of 13); Nate holds the word on screen about 3 to 4 s.','Greg mostly ends on the payoff with no ask. Harry closes with tomorrow\'s day number.','The payoff is a changed state or a score: "Claude got paid on 61 out of the 100 jobs for $12,564 total" (Nate; the video\'s claim, unchecked).']),'seen')
SS+=panel('Frame for Rahul (30 to 60 s)', '<p class="hint">Use only for work you have actually done.</p>'+ol(['Hook, 0 to 3 s: "I built X that does Y." or "Most people do X. It fails because Y."','Pain, 3 to 10 s: one real moment, with a number.','Build or steps, 10 to 35 s: three moves, each a verb and a reason, each shown on screen.','Proof, 35 to 45 s: real output, one real number.','Limit: one line on what it does not do yet.','End: one ask, or the payoff line.'])+'<p>Edit for voice and keep the creator\'s order: voice-only edits beat the original in 10 of 16 judge pairs, reordering lost.</p>','inferred')
json.dump({'ledit':('Editing styles',EL),'sedit':('Editing styles',ES),'lscript':('Script-writing styles',SL),'sscript':('Script-writing styles',SS)}, open('/home/user/merge/tabs/pages_manual2.json','w'), ensure_ascii=False)
print(len(EL),len(ES),len(SL),len(SS))
