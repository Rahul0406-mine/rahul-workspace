---
excalidraw-plugin: parsed
tags: [excalidraw]
generated: true
---
==Switch to Excalidraw view in the More Options menu of this document.==

# Excalidraw Data

## Text Elements
gtm-starter-kit: a context repo (ICP, signals, personas) that five skills read to research, score and campaign, kept fresh by a weekly loop ^note-0-tex1

gtm-starter-kit / 15 steps, 6 lanes ^centre-tex2

1 Fill the context / 4 steps / - Setup skill: domain in, repo filled / - Refinement pass: 5 questions / - Context layer: CLAUDE.md plus context/ / - real time, daily, weekly ^lane-intake-tex2

2 Route and score / 3 steps / - Signal routing decision tree / - 70 fit plus 30 signal / - Signal decay and weekly re-score ^lane-qualify-tex2

3 Research and write / 3 steps / - 5 steps, 20 to 40 minutes / - 6 steps, 2 to 4 hours / - Playbooks and the campaign build... ^lane-draft-tex2

4 Human review / 2 steps / - AE approves Tier 1 within 48 hours / - SDR reviews touch 1 of Tier 2 ^lane-approve-tex2

5 Send / 1 step / - Sequence loaded and sent in the... ^lane-send-tex2

6 Measure and refresh / 2 steps / - Sync scripts pull results / - Weekly update skill ^lane-store-tex2

Solid border = read in the repo. Lanes are my grouping of the steps; details are in the flow file. ^note-22-tex1

1. Signal detection: real / time, daily, weekly ^p2-detect-tex2

2. Signal routing decision / tree ^p2-route-tex2

3. ICP scoring skill: 70 fit / plus 30 signal ^p2-score-tex2

4. Account research skill: 5 / steps, 20 to 40 minutes ^p2-research-tex2

5. Signal to sequence skill: / 6 steps, 2 to 4 hours ^p2-seq-tex2

6. AE approves Tier 1 within / 48 hours ^p2-ae-tex2

7. Sequence loaded and sent / in the user's outbound tool ^p2-send-tex2

signal fires ^arr-p2-detect-rec1-p2-route-rec1-tex2

Tier 1 ^arr-p2-score-rec1-p2-research-rec1-tex2

approved ^arr-p2-ae-rec1-p2-send-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-48-tex1

1. Sync scripts pull results ^p3-sync-tex2

2. Weekly update skill ^p3-weekly-tex2

3. Signal decay and weekly / re-score ^p3-decay-tex2

4. ICP scoring skill: 70 fit / plus 30 signal ^p3-score-tex2

re-score ^arr-p3-weekly-rec1-p3-decay-rec1-tex2

tier changes ^arr-p3-decay-rec1-p3-score-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-63-tex1

%%
## Drawing
```json
{
 "type": "excalidraw",
 "version": 2,
 "source": "Building/excalidraw-redesign/build_redesign.py",
 "elements": [
  {
   "id": "note-0-tex1",
   "type": "text",
   "x": 0,
   "y": -90,
   "width": 2800,
   "height": 35.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 3001,
   "version": 1,
   "versionNonce": 3001,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "gtm-starter-kit: a context repo (ICP, signals, personas) that five skills read to research, score and campaign, kept fresh by a weekly loop",
   "originalText": "gtm-starter-kit: a context repo (ICP, signals, personas) that five skills read to research, score and campaign, kept fresh by a weekly loop",
   "fontSize": 28,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 28,
   "autoResize": true
  },
  {
   "id": "frame-View 1-fra1",
   "type": "frame",
   "x": 0,
   "y": 0,
   "width": 1900,
   "height": 738,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 3002,
   "version": 1,
   "versionNonce": 3002,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "name": "View 1 of 3: the repo by stage (15 steps in 6 lanes)"
  },
  {
   "id": "centre-rec1",
   "type": "rectangle",
   "x": 730.0,
   "y": 279.0,
   "width": 440,
   "height": 76,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffffff",
   "fillStyle": "solid",
   "strokeWidth": 3,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3003,
   "version": 1,
   "versionNonce": 3003,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "centre-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-intake-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-qualify-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-draft-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-approve-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-send-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-store-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "centre-tex2",
   "type": "text",
   "x": 742.0,
   "y": 292.0,
   "width": 416,
   "height": 50.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3004,
   "version": 1,
   "versionNonce": 3004,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "gtm-starter-kit\n15 steps, 6 lanes",
   "originalText": "gtm-starter-kit\n15 steps, 6 lanes",
   "fontSize": 20,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "centre-rec1",
   "lineHeight": 1.25,
   "baseline": 20,
   "autoResize": true
  },
  {
   "id": "lane-intake-rec1",
   "type": "rectangle",
   "x": 50,
   "y": 90,
   "width": 560,
   "height": 146,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3005,
   "version": 1,
   "versionNonce": 3005,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "lane-intake-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-intake-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-intake-tex2",
   "type": "text",
   "x": 62,
   "y": 103.0,
   "width": 536,
   "height": 120.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3006,
   "version": 1,
   "versionNonce": 3006,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1 Fill the context\n4 steps\n- Setup skill: domain in, repo filled\n- Refinement pass: 5 questions\n- Context layer: CLAUDE.md plus context/\n- real time, daily, weekly",
   "originalText": "1 Fill the context\n4 steps\n- Setup skill: domain in, repo filled\n- Refinement pass: 5 questions\n- Context layer: CLAUDE.md plus context/\n- real time, daily, weekly",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-intake-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-intake-rec1-arr1",
   "type": "arrow",
   "x": 730.0,
   "y": 298.0,
   "width": 120.0,
   "height": 135.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3007,
   "version": 1,
   "versionNonce": 3007,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -120.0,
     -135.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "centre-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.25
    ]
   },
   "endBinding": {
    "elementId": "lane-intake-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "lane-qualify-rec1",
   "type": "rectangle",
   "x": 50,
   "y": 296,
   "width": 560,
   "height": 126,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3008,
   "version": 1,
   "versionNonce": 3008,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "lane-qualify-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-qualify-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-qualify-tex2",
   "type": "text",
   "x": 62,
   "y": 309.0,
   "width": 536,
   "height": 100.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3009,
   "version": 1,
   "versionNonce": 3009,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "2 Route and score\n3 steps\n- Signal routing decision tree\n- 70 fit plus 30 signal\n- Signal decay and weekly re-score",
   "originalText": "2 Route and score\n3 steps\n- Signal routing decision tree\n- 70 fit plus 30 signal\n- Signal decay and weekly re-score",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-qualify-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-qualify-rec1-arr1",
   "type": "arrow",
   "x": 730.0,
   "y": 317.0,
   "width": 120.0,
   "height": 42.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3010,
   "version": 1,
   "versionNonce": 3010,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -120.0,
     42.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "centre-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "lane-qualify-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "lane-draft-rec1",
   "type": "rectangle",
   "x": 50,
   "y": 482,
   "width": 560,
   "height": 126,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ebfbee",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3011,
   "version": 1,
   "versionNonce": 3011,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "lane-draft-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-draft-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-draft-tex2",
   "type": "text",
   "x": 62,
   "y": 495.0,
   "width": 536,
   "height": 100.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3012,
   "version": 1,
   "versionNonce": 3012,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3 Research and write\n3 steps\n- 5 steps, 20 to 40 minutes\n- 6 steps, 2 to 4 hours\n- Playbooks and the campaign build...",
   "originalText": "3 Research and write\n3 steps\n- 5 steps, 20 to 40 minutes\n- 6 steps, 2 to 4 hours\n- Playbooks and the campaign build...",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-draft-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-draft-rec1-arr1",
   "type": "arrow",
   "x": 730.0,
   "y": 336.0,
   "width": 120.0,
   "height": 209.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3013,
   "version": 1,
   "versionNonce": 3013,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -120.0,
     209.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "centre-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.75
    ]
   },
   "endBinding": {
    "elementId": "lane-draft-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "lane-approve-rec1",
   "type": "rectangle",
   "x": 1290,
   "y": 90,
   "width": 560,
   "height": 106,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffe3e3",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3014,
   "version": 1,
   "versionNonce": 3014,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "lane-approve-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-approve-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-approve-tex2",
   "type": "text",
   "x": 1302,
   "y": 103.0,
   "width": 536,
   "height": 80.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3015,
   "version": 1,
   "versionNonce": 3015,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4 Human review\n2 steps\n- AE approves Tier 1 within 48 hours\n- SDR reviews touch 1 of Tier 2",
   "originalText": "4 Human review\n2 steps\n- AE approves Tier 1 within 48 hours\n- SDR reviews touch 1 of Tier 2",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-approve-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-approve-rec1-arr1",
   "type": "arrow",
   "x": 1170.0,
   "y": 298.0,
   "width": 120.0,
   "height": 155.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3016,
   "version": 1,
   "versionNonce": 3016,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     120.0,
     -155.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "centre-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.25
    ]
   },
   "endBinding": {
    "elementId": "lane-approve-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "lane-send-rec1",
   "type": "rectangle",
   "x": 1290,
   "y": 256,
   "width": 560,
   "height": 86,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#f3d9fa",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3017,
   "version": 1,
   "versionNonce": 3017,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "lane-send-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-send-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-send-tex2",
   "type": "text",
   "x": 1302,
   "y": 269.0,
   "width": 536,
   "height": 60.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3018,
   "version": 1,
   "versionNonce": 3018,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5 Send\n1 step\n- Sequence loaded and sent in the...",
   "originalText": "5 Send\n1 step\n- Sequence loaded and sent in the...",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-send-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-send-rec1-arr1",
   "type": "arrow",
   "x": 1170.0,
   "y": 317.0,
   "width": 120.0,
   "height": 18.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3019,
   "version": 1,
   "versionNonce": 3019,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     120.0,
     -18.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "centre-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "lane-send-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "lane-store-rec1",
   "type": "rectangle",
   "x": 1290,
   "y": 402,
   "width": 560,
   "height": 106,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#e3fafc",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3020,
   "version": 1,
   "versionNonce": 3020,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "lane-store-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-store-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-store-tex2",
   "type": "text",
   "x": 1302,
   "y": 415.0,
   "width": 536,
   "height": 80.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3021,
   "version": 1,
   "versionNonce": 3021,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "6 Measure and refresh\n2 steps\n- Sync scripts pull results\n- Weekly update skill",
   "originalText": "6 Measure and refresh\n2 steps\n- Sync scripts pull results\n- Weekly update skill",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-store-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-store-rec1-arr1",
   "type": "arrow",
   "x": 1170.0,
   "y": 336.0,
   "width": 120.0,
   "height": 119.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3022,
   "version": 1,
   "versionNonce": 3022,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     120.0,
     119.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "centre-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.75
    ]
   },
   "endBinding": {
    "elementId": "lane-store-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "note-22-tex1",
   "type": "text",
   "x": 50,
   "y": 678,
   "width": 1800,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 1-fra1",
   "roundness": null,
   "seed": 3023,
   "version": 1,
   "versionNonce": 3023,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Solid border = read in the repo. Lanes are my grouping of the steps; details are in the flow file.",
   "originalText": "Solid border = read in the repo. Lanes are my grouping of the steps; details are in the flow file.",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "frame-View 2-fra1",
   "type": "frame",
   "x": 2200,
   "y": 0,
   "width": 1570,
   "height": 580,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 3024,
   "version": 1,
   "versionNonce": 3024,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "name": "View 2 of 3: Signal to send"
  },
  {
   "id": "p2-detect-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 110,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3025,
   "version": 1,
   "versionNonce": 3025,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-detect-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-detect-rec1-p2-route-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-detect-tex2",
   "type": "text",
   "x": 2252,
   "y": 140.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3026,
   "version": 1,
   "versionNonce": 3026,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1. Signal detection: real\ntime, daily, weekly",
   "originalText": "1. Signal detection: real\ntime, daily, weekly",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-detect-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-route-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 110,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3027,
   "version": 1,
   "versionNonce": 3027,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-route-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-detect-rec1-p2-route-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-route-rec1-p2-score-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-route-tex2",
   "type": "text",
   "x": 2652,
   "y": 140.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3028,
   "version": 1,
   "versionNonce": 3028,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "2. Signal routing decision\ntree",
   "originalText": "2. Signal routing decision\ntree",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-route-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-score-rec1",
   "type": "rectangle",
   "x": 3040,
   "y": 110,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3029,
   "version": 1,
   "versionNonce": 3029,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-score-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-route-rec1-p2-score-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-score-rec1-p2-research-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-score-tex2",
   "type": "text",
   "x": 3052,
   "y": 140.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3030,
   "version": 1,
   "versionNonce": 3030,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3. ICP scoring skill: 70 fit\nplus 30 signal",
   "originalText": "3. ICP scoring skill: 70 fit\nplus 30 signal",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-score-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-research-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 110,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ebfbee",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3031,
   "version": 1,
   "versionNonce": 3031,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-research-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-score-rec1-p2-research-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-research-rec1-p2-seq-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-research-tex2",
   "type": "text",
   "x": 3452,
   "y": 140.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3032,
   "version": 1,
   "versionNonce": 3032,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4. Account research skill: 5\nsteps, 20 to 40 minutes",
   "originalText": "4. Account research skill: 5\nsteps, 20 to 40 minutes",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-research-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-seq-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 330,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ebfbee",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3033,
   "version": 1,
   "versionNonce": 3033,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-seq-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-research-rec1-p2-seq-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-seq-rec1-p2-ae-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-seq-tex2",
   "type": "text",
   "x": 3452,
   "y": 360.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3034,
   "version": 1,
   "versionNonce": 3034,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5. Signal to sequence skill:\n6 steps, 2 to 4 hours",
   "originalText": "5. Signal to sequence skill:\n6 steps, 2 to 4 hours",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-seq-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-ae-rec1",
   "type": "rectangle",
   "x": 3040,
   "y": 330,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffe3e3",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3035,
   "version": 1,
   "versionNonce": 3035,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-ae-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-seq-rec1-p2-ae-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-ae-rec1-p2-send-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-ae-tex2",
   "type": "text",
   "x": 3052,
   "y": 360.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3036,
   "version": 1,
   "versionNonce": 3036,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "6. AE approves Tier 1 within\n48 hours",
   "originalText": "6. AE approves Tier 1 within\n48 hours",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-ae-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-ae-dia3",
   "type": "diamond",
   "x": 3270,
   "y": 296,
   "width": 28,
   "height": 28,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#ffc9c9",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3037,
   "version": 1,
   "versionNonce": 3037,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-send-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 330,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#f3d9fa",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "dashed",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3038,
   "version": 1,
   "versionNonce": 3038,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-send-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-ae-rec1-p2-send-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-send-tex2",
   "type": "text",
   "x": 2652,
   "y": 360.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3039,
   "version": 1,
   "versionNonce": 3039,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "7. Sequence loaded and sent\nin the user's outbound tool",
   "originalText": "7. Sequence loaded and sent\nin the user's outbound tool",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-send-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p2-detect-rec1-p2-route-rec1-arr1",
   "type": "arrow",
   "x": 2510,
   "y": 160.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3040,
   "version": 1,
   "versionNonce": 3040,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-detect-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-route-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-detect-rec1-p2-route-rec1-tex2",
   "type": "text",
   "x": 2517.2,
   "y": 130.0,
   "width": 115.60000000000001,
   "height": 20,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3041,
   "version": 1,
   "versionNonce": 3041,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "signal fires",
   "originalText": "signal fires",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p2-route-rec1-p2-score-rec1-arr1",
   "type": "arrow",
   "x": 2910,
   "y": 160.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3042,
   "version": 1,
   "versionNonce": 3042,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-route-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-score-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-score-rec1-p2-research-rec1-arr1",
   "type": "arrow",
   "x": 3310,
   "y": 160.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3043,
   "version": 1,
   "versionNonce": 3043,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-score-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-research-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-score-rec1-p2-research-rec1-tex2",
   "type": "text",
   "x": 3343.6,
   "y": 130.0,
   "width": 62.800000000000004,
   "height": 20,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3044,
   "version": 1,
   "versionNonce": 3044,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Tier 1",
   "originalText": "Tier 1",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p2-research-rec1-p2-seq-rec1-arr1",
   "type": "arrow",
   "x": 3575.0,
   "y": 210,
   "width": 0.0,
   "height": 120,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3045,
   "version": 1,
   "versionNonce": 3045,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     0.0,
     120
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-research-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p2-seq-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "arr-p2-seq-rec1-p2-ae-rec1-arr1",
   "type": "arrow",
   "x": 3440,
   "y": 380.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3046,
   "version": 1,
   "versionNonce": 3046,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-seq-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-ae-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-ae-rec1-p2-send-rec1-arr1",
   "type": "arrow",
   "x": 3040,
   "y": 380.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3047,
   "version": 1,
   "versionNonce": 3047,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     -130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-ae-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-send-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-ae-rec1-p2-send-rec1-tex2",
   "type": "text",
   "x": 2934.8,
   "y": 350.0,
   "width": 80.4,
   "height": 20,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3048,
   "version": 1,
   "versionNonce": 3048,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "approved",
   "originalText": "approved",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "note-48-tex1",
   "type": "text",
   "x": 2240,
   "y": 520,
   "width": 1490,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 2-fra1",
   "roundness": null,
   "seed": 3049,
   "version": 1,
   "versionNonce": 3049,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list.",
   "originalText": "Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list.",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "frame-View 3-fra1",
   "type": "frame",
   "x": 2200,
   "y": 680,
   "width": 1570,
   "height": 360,
   "angle": 0,
   "strokeColor": "#868e96",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": null,
   "roundness": null,
   "seed": 3050,
   "version": 1,
   "versionNonce": 3050,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "name": "View 3 of 3: Monday loop"
  },
  {
   "id": "p3-sync-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 790,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#e3fafc",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3051,
   "version": 1,
   "versionNonce": 3051,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-sync-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-sync-rec1-p3-weekly-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-sync-tex2",
   "type": "text",
   "x": 2252,
   "y": 830.0,
   "width": 246,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3052,
   "version": 1,
   "versionNonce": 3052,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1. Sync scripts pull results",
   "originalText": "1. Sync scripts pull results",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-sync-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-weekly-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 790,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#e3fafc",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3053,
   "version": 1,
   "versionNonce": 3053,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-weekly-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-sync-rec1-p3-weekly-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-weekly-rec1-p3-decay-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-weekly-tex2",
   "type": "text",
   "x": 2652,
   "y": 830.0,
   "width": 246,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3054,
   "version": 1,
   "versionNonce": 3054,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "2. Weekly update skill",
   "originalText": "2. Weekly update skill",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-weekly-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-decay-rec1",
   "type": "rectangle",
   "x": 3040,
   "y": 790,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3055,
   "version": 1,
   "versionNonce": 3055,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-decay-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-weekly-rec1-p3-decay-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-decay-rec1-p3-score-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-decay-tex2",
   "type": "text",
   "x": 3052,
   "y": 820.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3056,
   "version": 1,
   "versionNonce": 3056,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3. Signal decay and weekly\nre-score",
   "originalText": "3. Signal decay and weekly\nre-score",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-decay-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-score-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 790,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#fff3bf",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3057,
   "version": 1,
   "versionNonce": 3057,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-score-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-decay-rec1-p3-score-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-score-tex2",
   "type": "text",
   "x": 3452,
   "y": 820.0,
   "width": 246,
   "height": 40.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3058,
   "version": 1,
   "versionNonce": 3058,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4. ICP scoring skill: 70 fit\nplus 30 signal",
   "originalText": "4. ICP scoring skill: 70 fit\nplus 30 signal",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-score-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p3-sync-rec1-p3-weekly-rec1-arr1",
   "type": "arrow",
   "x": 2510,
   "y": 840.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3059,
   "version": 1,
   "versionNonce": 3059,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p3-sync-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-weekly-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-weekly-rec1-p3-decay-rec1-arr1",
   "type": "arrow",
   "x": 2910,
   "y": 840.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3060,
   "version": 1,
   "versionNonce": 3060,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p3-weekly-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-decay-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-weekly-rec1-p3-decay-rec1-tex2",
   "type": "text",
   "x": 2934.8,
   "y": 810.0,
   "width": 80.4,
   "height": 20,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3061,
   "version": 1,
   "versionNonce": 3061,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "re-score",
   "originalText": "re-score",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p3-decay-rec1-p3-score-rec1-arr1",
   "type": "arrow",
   "x": 3310,
   "y": 840.0,
   "width": 130,
   "height": 0.0,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3062,
   "version": 1,
   "versionNonce": 3062,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "points": [
    [
     0,
     0
    ],
    [
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p3-decay-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-score-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-decay-rec1-p3-score-rec1-tex2",
   "type": "text",
   "x": 3317.2,
   "y": 810.0,
   "width": 115.60000000000001,
   "height": 20,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3063,
   "version": 1,
   "versionNonce": 3063,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "tier changes",
   "originalText": "tier changes",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "note-63-tex1",
   "type": "text",
   "x": 2240,
   "y": 980,
   "width": 1490,
   "height": 20.0,
   "angle": 0,
   "strokeColor": "#1864ab",
   "backgroundColor": "transparent",
   "fillStyle": "solid",
   "strokeWidth": 1,
   "strokeStyle": "solid",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3064,
   "version": 1,
   "versionNonce": 3064,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list.",
   "originalText": "Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list.",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "left",
   "verticalAlign": "top",
   "containerId": null,
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  }
 ],
 "appState": {
  "gridSize": null,
  "viewBackgroundColor": "#ffffff"
 },
 "files": {}
}
```
%%
