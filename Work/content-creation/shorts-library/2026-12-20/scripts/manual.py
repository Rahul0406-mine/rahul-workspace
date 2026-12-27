import json, sys
sys.path.insert(0,'/home/user/merge/tabs')
def table(head, rows): return '<div class="lfscroll"><table><thead><tr>'+''.join('<th>%s</th>'%h for h in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>%s</td>'%c for c in r)+'</tr>' for r in rows)+'</tbody></table></div>'
def panel(h, body, conf=None): return '<div class="panel"><h2>%s%s</h2>%s</div>'%(h, (' <span class="conf %s">%s</span>'%(conf,conf)) if conf else '', body)
def ul(items): return '<ul>'+''.join('<li>%s</li>'%x for x in items)+'</ul>'
def ol(items): return '<ol>'+''.join('<li>%s</li>'%x for x in items)+'</ol>'
FIXED=panel('Fixed section (Rahul decides)', '<p class="hint">This section is yours. Claude does not change it unless you ask.</p><p>Rule already on record: use these frames only for work you have actually done (from your content-creation rules).</p>')
SRC='<p class="hint">Long form: 27 videos on 5 channels (long-form study) plus one long video per creator in the motion libraries. Short form: 36 shorts from 4 creators (shorts study). Tags: <b>measured</b> is a number from a script, <b>seen</b> is read from frames or captions, <b>inferred</b> is our reading. No retention or viewer data anywhere. Updated 2026-12-20.</p>'

E='<h1>Editing styles: long and short form</h1>'+SRC+FIXED
E+=panel('Pace and cuts', table(['Creator','Form','Cuts per minute','Median shot','What it means'],[
 ['Nick Saraev','Long (57 min tutorial)','2.99','3.53 s','Published videos cut every 0.7 to 0.8 s (26 to 45 a minute); the tutorial and final intro hold shots about 6 s. Two paces, never average them.'],
 ['Nate Herk','Long (39 tricks)','9.93','5.3 s','Steady 8.8 to 11.8 a minute; his usage limit video opens at 15 in the first minute.'],
 ['Andres Vidoza','Long','9.5 to 19.9','longest 30 to 46 s','Steady through all four quarters. The calm voice works because the picture keeps moving.'],
 ['NetworkChuck','Long','10 to 26 first 30 s, then 1.5 to 11','-','Edit the opening hard, let demos run. Screen zooms are undercounted by the detector.'],
 ['Diandra Escobar','Long','6.37','6.06 s','Face full frame 77% of the time.'],
 ['Harry Long','Long','5.3','5.51 s','By stretch: opening 3, middle 5, late 1 (video 1).'],
 ['Greg Isenberg','Long','5.05','5.1 s','60 s windows range 0 to 17, median 5.'],
 ['AI LABS','Long (faceless)','2.5 to 7.8','-','Animation inside a shot is not counted, so the screen changes more than this.'],
 ['Tim Yakubson','Long','2.3 to 5.7','-','Long quiet loading stretches are his weak spot.'],
 ['Nate Herk','Short (13)','median 25.3 (0 to 32.2)','2.19 s','Switches every 1 to 3 s between full card, card over face and full-face punch-in.'],
 ['Nick Saraev','Short (5)','median 15.6 (9.5 to 25.8)','2.92 s','Hard cuts with a background colour swap; punch-in to full face at key lines.'],
 ['Greg Isenberg','Short (16)','median 0 (0 to 30)','-','His 8 doodle videos have no hard cuts; the drawing carries the motion (in one measured video something changes about every 2 s).'],
 ['Harry Long','Short (2)','2.7 to 3.3','about 11 s','Static desk shot plus slides.']])+
 '<p><b>Rules.</b> Long form: cut hard at the start, then let real action run. Read the cut rate by section, never as one whole-video average (from the audit). Short form: Nate, Nick and Greg keep the screen changing every few seconds, but it does not have to be a cut: a word build, a new card or a drawing step counts. Harry is the slow exception.</p>','measured')
E+=panel('Shot mix and layouts', '<h3>Long form, share of time</h3>'+table(['Creator','Screen or text','Graphic','Face full','B-roll'],[
 ['Nick Saraev','67%','16%','11%','6%'],['Nate Herk','49%','10%','40%','2%'],['Greg Isenberg','44%','37%','16%','3%'],['Harry Long','10%','44%','27%','20%'],['Diandra Escobar','10%','6%','77%','7%']])+
 '<p>Screen recordings sit in a window frame with the face in a small framed box (NetworkChuck, Nick). AI LABS has no presenter: animated icons and cards for ideas, real screen recordings for actions, docs pages with the quoted words highlighted.</p>'+
 '<h3>Short form, templates</h3>'+table(['Creator','Template','Videos'],[
 ['Greg Isenberg','Doodle explainer: off-white paper, marker capitals, title fixed top, speaker box top right, drawing builds below, podcast footer','8'],
 ['Greg Isenberg','Serif motion graphics: cream or dark mint, serif captions with italic coloured key words, interface cards, strong zooms','6'],
 ['Greg Isenberg','Plain talking head: full-frame face, white caps in a translucent orange box','2'],
 ['Nate Herk','Fast card switching: document card, card over face in a rounded window, full-face punch-in','8'],
 ['Nate Herk','Head plus card: face top, white hook card, phrase captions mid chest, interface card below','2'],
 ['Nate Herk','Sponsor or explainer variants','3'],
 ['Nick Saraev','Graphic top, face bottom: grid paper that changes colour, title with handwritten accent, face in a rounded window','5'],
 ['Harry Long','Advent desk: day banner, door transition, mock LinkedIn posts, face in a circle','2']])+
 '<p>Shared in shorts: a flat designed background (paper, cream, grid) with the face in a box, not a room.</p>','seen')
E+=panel('B-roll and what is on screen', ul([
 '<b>Show the noun at the moment it is said.</b> The strongest shared habit in shorts: a drawing (Greg), an interface card (Nate), a demo clip (Nick), a mock post (Harry).',
 'Long form does the same: AI LABS shows an 11 minute counter beside a 0 minute one on "11 minutes"; in the first 150 seconds of Vidoza\'s Mac video almost every frame shows the thing he is saying.',
 'Draw on results: circles and arrows on the output (NetworkChuck), a coral ring on a detail (Nate shorts), a highlight on quoted docs lines (AI LABS, Nate).',
 'Never leave a loading bar silent (Tim\'s weak spot). NetworkChuck fills install waits with a ritual line ("while our VPS is brewing").',
 'On-screen text in long form is a label of a few words, not a copy of the narration (AI LABS).']),'seen')
E+=panel('Captions', table(['Creator','Form','Style'],[
 ['Nick Saraev','Long','1 to 2 words, lower case, white bold sans, centred under the capture'],
 ['Diandra Escobar','Long','White and cyan bold capitals over the face, 2 to 4 words, key word cyan'],
 ['Greg Isenberg','Long','White bold sans lower left, last word dim then brightening'],
 ['Nate Herk','Long','No word captions on sampled frames; big headline cards carry the text (inferred)'],
 ['Nate Herk','Short','Word by word: current word white, past words grey; italic serif caps under cards with one coral keyword; bold sans over the face'],
 ['Nick Saraev','Short','1 to 3 word white phrase on a dark pill, keyword boxed or filled from grey to solid'],
 ['Greg Isenberg','Short','Doodle: no running captions, marker capitals typed with a highlighter swipe. Serif: italic coloured key words. Talking head: 2 to 4 caps in an orange box'],
 ['Harry Long','Short','No running captions; banners and pills only']])+
 '<p><b>Rule (shorts):</b> 1 to 5 words, built word by word, in one fixed place, one key word in the accent colour.</p>','seen')
E+=panel('Type, colour and emphasis', ul([
 '<b>One key word gets the colour:</b> highlighter swipe (Greg), italic serif or coloured block (Nate), blue box (Nick), gold banner (Harry).',
 '<b>Two type voices:</b> a heavy sans or marker for the line, a serif or handwritten accent for the key word.',
 '<b>A label that stays or returns:</b> Greg\'s question and footer, Nick\'s title, Harry\'s day banner.',
 'Fonts (closest matches): Greg shorts Patrick Hand, Caveat, Georgia-like serif; Nate Instrument Serif italic, Inter, Figtree, JetBrains Mono; Nick Poppins, Caveat, Inter Tight, Bricolage Grotesque; Harry Inter with a gold connected script.',
 'Long-form grounds: Nick grain paper behind cards and charcoal with an orange glow; Diandra dark teal with cyan; Nate near black (53% of pixels) with coral or teal; Greg near white (63% of pixels).'])+'<p>Every font pairing, colour scheme and component can be tried in each creator\'s Style lab (top row).</p>','seen')
E+=panel('Transitions and camera', table(['Creator','Long form','Short form'],[
 ['Greg Isenberg','Podcast bumper, sponsor card, hard cut; zoom in 1.1% of seconds','Carry-over: one object stays and slides into the next scene, the rest leaves; magnifier wipe; card collapses into the next drawing'],
 ['Nate Herk','Hard cut face to screen, pill callout pops over the face, dissolve or push; zoom 2.2% of seconds','Hard cuts between layouts, blur push-in on documents, card crossfades, forward camera moves through 3D scenes'],
 ['Nick Saraev','Blur wipe between graphics, hard cut to full face; zoom 0.4% of seconds','Hard cut with background colour swap, card flip, device shrinks into a card stack'],
 ['Harry Long','Solid blue wipe, cyan light bloom wipe; zoom 3.9% of seconds','Calendar door splits into the date card, hard cut desk to slides'],
 ['Diandra Escobar','Hard cuts; scale change in 10.3% of seconds, 128 punch-ins','No shorts studied']]),'measured')
E+=panel('Sound', table(['Creator','Short-form loudness','Voice above other sound (median)','Sound rises on a cut'],[
 ['Nate Herk','-22 to -14 LUFS, median -14.4','8.0 dB','32 of 131'],['Nick Saraev','-14.4 to -14.1 LUFS','27.5 dB','4 of 18'],['Greg Isenberg','-19.3 to -10.5 LUFS, median -16.7','13.6 dB','11 of 73'],['Harry Long','about -25 LUFS','13.5 dB','0 of 0']])+
 ul(['Voice first everywhere. Where there is a sound bed it sits well under the voice.','Effects on cuts are not a habit: only a minority of sudden sound rises land on a cut.','No track names in any video\'s metadata. We never name a song or an effect type.','Long-form speech speed: Nate 257, Nick 251, Harry 203, Diandra 189, Greg 158 words a minute (motion-library videos).']),'measured')
E+=panel('Edit checklist', '<p class="hint">Our reading of the above, not tested on viewers.</p><h3>Short form</h3>'+ol(['Something changes every few seconds: a cut, a card or a word build.','The picture shows the noun as it is spoken.','Captions 1 to 5 words, one fixed place, one key word coloured.','Face in a box over a flat designed ground; punch in to full face for the key line and the ask.','Voice clearly on top; master near -14 LUFS like Nate and Nick.'])+'<h3>Long form</h3>'+ol(['Cut hard at the start, then let demos run.','Screen share in a frame with the face in a small box; zoom or circle the result.','A label of a few words, not a copy of the narration.','Fill or cut every wait; never a silent loading bar.','Check your own cut rate by section, not as one average.']),'inferred')

S='<h1>Script-writing styles: long and short form</h1>'+SRC+FIXED
S+=panel('The core difference', table(['','Long form','Short form'],[
 ['Engine','One question with a chain of smaller ones. Length is fine while something is unanswered.','The first sentence carries the whole promise. Payoff early, steps in order.'],
 ['Holding attention','A small loop every 1 to 3 minutes, always paid; each section ends by creating the next.','Hinge lines that reopen attention ("Here\'s what you need to do instead", "So how does it work?").'],
 ['Catch or twist','Hold it back, but only a concrete one.','Do not hold the catch to the end: reordered scripts lost on hold, 15.2 to 12.5 (AI judges).'],
 ['Ending','Answer the opening question, one ask, the next video.','One thing: a comment word, the payoff line, or tomorrow\'s episode.']]),'inferred')
S+=panel('Hooks', '<h3>Long form, first 30 to 45 seconds</h3><p>Four jobs: what is wrong or possible, why you, proof, what you will get.</p>'+table(['Move','Creator','Line'],[
 ['Command or paradox','NetworkChuck','"You need to learn Git right now."'],['Famous thing, one problem','AI LABS','"OpenAI\'s SkyeDive is incredible, but there\'s one big problem"'],['Personal stakes','Andres Vidoza','"I\'ve been struggling, man."'],['Best line first','Jordan Pulmano','"first post for no one"'],['Demand he has seen','Tim Yakubson','"I keep on getting DMs about"']])+
 '<h3>Short form, first 3 seconds</h3>'+table(['Creator','Hook types (count)'],[
 ['Nate Herk (13)','own build or run 4, news or big name 3, "If you..." 3, "You can now..." 2, shared pain reversed 1'],
 ['Greg Isenberg (16)','names the idea 4, says something is wrong 4, promises an outcome 3, asks a question 2, other 3'],
 ['Nick Saraev (5)','a finished claim about something new or free 5 of 5; "just" plus an action 4; a borrowed big name 4'],
 ['Harry Long (2)','greeting and series name 2 of 2; the topic lands at about 10 seconds']])+
 '<h3>What the opening tests showed (AI judges, no viewers)</h3>'+table(['Opening','Score of 100'],[
 ['Inside a moment: something visible happening, then the stakes','83.5 and 84.3'],['The finished result','78.9'],['Verdict first with a concrete catch','75.6'],['A list of tests or rules','63.0'],['Raw originals: greeting, subscribe ask, credentials, "in this video"','47.1']])+
 '<p>For shorts, swap in a moment opening only when the original first line is weak: it helped Greg (73 to 76) and Harry (64 to 75) and hurt Nate (80 to 74) and Nick (77 to 72).</p>','seen')
S+=panel('Structure', '<h3>Long form sheet</h3>'+table(['Block','Time','Write down'],[
 ['Cold open','0:00 to 0:15','the problem in one breath; show it'],['Contract','0:15 to 0:45','what you will test, what you got wrong or will reveal later'],['Why care','0:45 to 2:00','the cost of leaving it as is'],['Sections, 4 to 6','2 to 4 min each','viewer\'s question, try it, result, what broke'],['Midpoint','about half','the risky test or "my favourite part"'],['Honest turn','about 75%','where it fails, who should not use it'],['Verdict','last 1 to 2 min','answer the opening question in one line'],['Close','20 s','one question to viewers, next video']])+
 '<h3>Short form shapes</h3>'+table(['Creator','Shape'],[
 ['Greg Isenberg','Idea: name, pain or market, mechanism, price, how to sell it. Workflow: mistake or promise, then First, Next, Finally.'],
 ['Nate Herk','Result, pain, what I built, how it behaves, comment word. Or news, what really happened, what it means for you, fix or question.'],
 ['Nick Saraev','Claim, "It\'s called X", free, Normally (old way), With this (new way), demo or numbers, one limit, "just comment X".'],
 ['Harry Long','Greeting, day, tip, why it matters, how to do it, takeaway, see you tomorrow.']])+
 '<p>Picking a structure from what you have, and the scored rules, are on the Copywriting learnings tab.</p>','seen')
S+=panel('Voice and word choice', table(['','Long form','Short form'],[
 ['Words','Loose words, tight order: thinking out loud on fixed beats. Vidoza uses about 6 to 7.5 filler words a minute and keeps self-corrections.','Plain words and concrete nouns, "you" as subject. Jargon only as a tool name followed by what it does.'],
 ['Questions','NetworkChuck voices the viewer\'s questions 1.3 to 2.7 times a minute, about double the others.','Self-asked hinges: "So how does it work?", "What do I mean by this?"'],
 ['Proof','"We tested it" with a number (AI LABS); a live result with a countdown (NetworkChuck).','Numbers persuade: pairs (3.5 s against 19 ms) and own results (61 of 100 jobs paid).'],
 ['Trust','Say the doubt, the mistake, the honest no: "Am I going to use this? No."','One honest limit: "Setting it up takes a bit more than just downloading an app."'],
 ['Rhythm','A short sentence after a long one.','Short declaratives; Nate starts the next step with "So" in 12 of 13 and says "just" in all 13.']])+
 '<h3>Speed, words a minute</h3>'+table(['Long form','Short form'],[
 ['AI LABS 218 to 234, NetworkChuck 217 to 232, Tim 206 to 223, Jordan 191 to 209, Vidoza 165 to 169','Nick 247 to 296, Nate 220 to 285, Harry 213 to 234, Greg 149 to 221']]),'seen')
S+=panel('Payoff and endings', ul([
 'Long: end by answering the opening, then one ask and the next video. Vidoza asks a viewer question and promises the next video; NetworkChuck gives something instead of only asking.',
 'Long, do not: end on "I guess we\'ll see", invite viewers to skip ahead, open with credentials.',
 'Short: a comment keyword in 13 of 36 (Nick 5 of 5, Nate 8 of 13); Nate holds the word on screen about 3 to 4 s. Greg mostly ends on the payoff with no ask. Harry closes with tomorrow\'s day number.',
 'Short payoff is a changed state or a score: "Claude got paid on 61 out of the 100 jobs for $12,564 total" (Nate; the video\'s claim, unchecked).']),'seen')
S+=panel('Script frames for Rahul', '<p class="hint">Use only for work you have actually done. The claims you make must be your own measured results.</p><h3>Short (30 to 60 s)</h3>'+ol(['Hook, 0 to 3 s: "I built X that does Y." or "Most people do X. It fails because Y."','Pain, 3 to 10 s: one real moment, with a number.','Build or steps, 10 to 35 s: three moves, each a verb and a reason, each shown on screen.','Proof, 35 to 45 s: real output, one real number.','Limit: one line on what it does not do yet.','End: one ask, or the payoff line.'])+
 '<h3>Long (12 to 20 min)</h3>'+ol(['Cold open on a moment from your own run, then the stakes.','Contract: what you will test and what you got wrong.','4 to 6 sections: question, try, result, what broke; a paid loop every 1 to 3 minutes.','Honest turn at about 75%.','Verdict that answers the opening; one ask; next video.'])+
 '<p>Speak from a card of 6 to 8 beats, not a full script. Edit for voice and keep the creator\'s order: voice-only edits beat the original in 10 of 16 judge pairs, reordering lost.</p>','inferred')
json.dump({'edit':('Editing styles',E),'script':('Script-writing styles',S)}, open('/home/user/merge/tabs/pages_manual.json','w'), ensure_ascii=False)
print(len(E),len(S))
