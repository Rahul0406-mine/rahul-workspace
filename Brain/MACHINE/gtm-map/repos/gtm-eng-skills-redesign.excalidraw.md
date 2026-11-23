---
excalidraw-plugin: parsed
tags: [excalidraw]
generated: true
---
==Switch to Excalidraw view in the More Options menu of this document.==

# Excalidraw Data

## Text Elements
gtm-eng-skills: two real pipelines (signal discovery, warm intro) plus a skill library ^note-0-tex1

gtm-eng-skills / 25 steps, 6 lanes ^centre-tex2

1 Intake and research / 8 steps / - Discover company and ecosystem / - Step 1: Prepare input CSV / - Step 1.0.5: Do not re-contact index / - Extract website pages and job listings / + 4 more ^lane-intake-tex2

2 Qualify and score / 9 steps / - Step 1.5: Generate vertical configs / - Step 3: Quality gate / - Step 3.5: Review configs against data / - Step 4: Differential analysis / + 5 more ^lane-qualify-tex2

3 Draft and report / 3 steps / - Step 7: Top 10 net-new prospects / - Draft asks / - Inbound qualification workflows ^lane-draft-tex2

4 Human approval / 3 steps / - Human review and approval / - Reconcile by hand / - Slack button listener ^lane-approve-tex2

5 Send / 1 step / - Dry run, then send via LinkedIn ^lane-send-tex2

6 Queue and store / 1 step / - 8. Direct outreach queue ^lane-store-tex2

Solid border = read in the repo. Lanes are my grouping of the steps; details are in the flow file. ^note-22-tex1

1. Step 0 and 0.5: Discover / company and ecosystem ^p2-a0-tex2

2. Step 1: Prepare input CSV ^p2-a1-tex2

3. Step 1.0.5: Do not re- / contact index ^p2-a105-tex2

4. Step 1.5: Generate / vertical configs ^p2-a15-tex2

5. Step 2: Extract website / pages and job listings ^p2-a2-tex2

6. Step 3: Quality gate ^p2-a3-tex2

7. Step 3.5: Review configs / against data ^p2-a35-tex2

8. Step 4: Differential / analysis ^p2-a4-tex2

9. Step 5 and 6: Report and / interpretation ^p2-a5-tex2

10. Step 7: Top 10 net-new / prospects ^p2-a7-tex2

findings ^arr-p2-a0-rec1-p2-a1-rec1-tex2

clean CSV ^arr-p2-a1-rec1-p2-a105-rec1-tex2

enriched CSV ^arr-p2-a2-rec1-p2-a3-rec1-tex2

gate passed ^arr-p2-a3-rec1-p2-a35-rec1-tex2

configs ok ^arr-p2-a35-rec1-p2-a4-rec1-tex2

signals ^arr-p2-a5-rec1-p2-a7-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-59-tex1

1. 1. Rank accounts ^p3-b0-tex2

2. 2 to 4. Dedupe contacts, / gap-fill preview, buying / committees ^p3-b1-tex2

3. 5 and 6. Audit org edges / and interactions ^p3-b2-tex2

4. 7. Score warm paths ^p3-b3-tex2

5. 8. Direct outreach queue ^p3-b4-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-75-tex1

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
   "text": "gtm-eng-skills: two real pipelines (signal discovery, warm intro) plus a skill library",
   "originalText": "gtm-eng-skills: two real pipelines (signal discovery, warm intro) plus a skill library",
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
   "height": 798,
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
   "name": "View 1 of 3: the repo by stage (25 steps in 6 lanes)"
  },
  {
   "id": "centre-rec1",
   "type": "rectangle",
   "x": 730.0,
   "y": 309.0,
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
   "y": 322.0,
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
   "text": "gtm-eng-skills\n25 steps, 6 lanes",
   "originalText": "gtm-eng-skills\n25 steps, 6 lanes",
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
   "height": 166,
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
   "height": 140.0,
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
   "text": "1 Intake and research\n8 steps\n- Discover company and ecosystem\n- Step 1: Prepare input CSV\n- Step 1.0.5: Do not re-contact index\n- Extract website pages and job listings\n+ 4 more",
   "originalText": "1 Intake and research\n8 steps\n- Discover company and ecosystem\n- Step 1: Prepare input CSV\n- Step 1.0.5: Do not re-contact index\n- Extract website pages and job listings\n+ 4 more",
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
   "y": 328.0,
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
   "y": 316,
   "width": 560,
   "height": 166,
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
   "y": 329.0,
   "width": 536,
   "height": 140.0,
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
   "text": "2 Qualify and score\n9 steps\n- Step 1.5: Generate vertical configs\n- Step 3: Quality gate\n- Step 3.5: Review configs against data\n- Step 4: Differential analysis\n+ 5 more",
   "originalText": "2 Qualify and score\n9 steps\n- Step 1.5: Generate vertical configs\n- Step 3: Quality gate\n- Step 3.5: Review configs against data\n- Step 4: Differential analysis\n+ 5 more",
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
   "y": 347.0,
   "width": 120.0,
   "height": 52.0,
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
     52.0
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
   "y": 542,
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
   "y": 555.0,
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
   "text": "3 Draft and report\n3 steps\n- Step 7: Top 10 net-new prospects\n- Draft asks\n- Inbound qualification workflows",
   "originalText": "3 Draft and report\n3 steps\n- Step 7: Top 10 net-new prospects\n- Draft asks\n- Inbound qualification workflows",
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
   "y": 366.0,
   "width": 120.0,
   "height": 239.0,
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
     239.0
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
   "height": 126,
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
   "seed": 3015,
   "version": 1,
   "versionNonce": 3015,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4 Human approval\n3 steps\n- Human review and approval\n- Reconcile by hand\n- Slack button listener",
   "originalText": "4 Human approval\n3 steps\n- Human review and approval\n- Reconcile by hand\n- Slack button listener",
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
   "y": 328.0,
   "width": 120.0,
   "height": 175.0,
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
     -175.0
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
   "y": 276,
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
   "y": 289.0,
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
   "text": "5 Send\n1 step\n- Dry run, then send via LinkedIn",
   "originalText": "5 Send\n1 step\n- Dry run, then send via LinkedIn",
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
   "y": 347.0,
   "width": 120.0,
   "height": 28.0,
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
     -28.0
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
   "y": 422,
   "width": 560,
   "height": 86,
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
   "y": 435.0,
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
   "seed": 3021,
   "version": 1,
   "versionNonce": 3021,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "6 Queue and store\n1 step\n- 8. Direct outreach queue",
   "originalText": "6 Queue and store\n1 step\n- 8. Direct outreach queue",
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
   "y": 366.0,
   "width": 120.0,
   "height": 99.0,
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
     99.0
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
   "y": 738,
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
   "height": 800,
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
   "name": "View 2 of 3: Niche signal discovery"
  },
  {
   "id": "p2-a0-rec1",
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
     "id": "p2-a0-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a0-rec1-p2-a1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a0-tex2",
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
   "text": "1. Step 0 and 0.5: Discover\ncompany and ecosystem",
   "originalText": "1. Step 0 and 0.5: Discover\ncompany and ecosystem",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a0-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a1-rec1",
   "type": "rectangle",
   "x": 2640,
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
   "seed": 3027,
   "version": 1,
   "versionNonce": 3027,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a0-rec1-p2-a1-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a1-rec1-p2-a105-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a1-tex2",
   "type": "text",
   "x": 2652,
   "y": 150.0,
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
   "text": "2. Step 1: Prepare input CSV",
   "originalText": "2. Step 1: Prepare input CSV",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a105-rec1",
   "type": "rectangle",
   "x": 3040,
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
   "seed": 3029,
   "version": 1,
   "versionNonce": 3029,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a105-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a1-rec1-p2-a105-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a105-rec1-p2-a15-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a105-tex2",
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
   "text": "3. Step 1.0.5: Do not re-\ncontact index",
   "originalText": "3. Step 1.0.5: Do not re-\ncontact index",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a105-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a15-rec1",
   "type": "rectangle",
   "x": 3440,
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
   "seed": 3031,
   "version": 1,
   "versionNonce": 3031,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a15-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a105-rec1-p2-a15-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a15-rec1-p2-a2-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a15-tex2",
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
   "text": "4. Step 1.5: Generate\nvertical configs",
   "originalText": "4. Step 1.5: Generate\nvertical configs",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a15-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a2-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 330,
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
   "seed": 3033,
   "version": 1,
   "versionNonce": 3033,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a2-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a15-rec1-p2-a2-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a2-rec1-p2-a3-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a2-tex2",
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
   "text": "5. Step 2: Extract website\npages and job listings",
   "originalText": "5. Step 2: Extract website\npages and job listings",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a2-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a3-rec1",
   "type": "rectangle",
   "x": 3040,
   "y": 330,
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
   "seed": 3035,
   "version": 1,
   "versionNonce": 3035,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a3-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a2-rec1-p2-a3-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a3-rec1-p2-a35-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a3-tex2",
   "type": "text",
   "x": 3052,
   "y": 370.0,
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
   "text": "6. Step 3: Quality gate",
   "originalText": "6. Step 3: Quality gate",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a3-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a35-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 330,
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
   "seed": 3037,
   "version": 1,
   "versionNonce": 3037,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a35-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a3-rec1-p2-a35-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a35-rec1-p2-a4-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a35-tex2",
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
   "seed": 3038,
   "version": 1,
   "versionNonce": 3038,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "7. Step 3.5: Review configs\nagainst data",
   "originalText": "7. Step 3.5: Review configs\nagainst data",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a35-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a4-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 330,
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
   "seed": 3039,
   "version": 1,
   "versionNonce": 3039,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a4-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a35-rec1-p2-a4-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a4-rec1-p2-a5-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a4-tex2",
   "type": "text",
   "x": 2252,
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
   "seed": 3040,
   "version": 1,
   "versionNonce": 3040,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "8. Step 4: Differential\nanalysis",
   "originalText": "8. Step 4: Differential\nanalysis",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a4-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a5-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 550,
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
   "seed": 3041,
   "version": 1,
   "versionNonce": 3041,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a5-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a4-rec1-p2-a5-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a5-rec1-p2-a7-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a5-tex2",
   "type": "text",
   "x": 2252,
   "y": 580.0,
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
   "seed": 3042,
   "version": 1,
   "versionNonce": 3042,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "9. Step 5 and 6: Report and\ninterpretation",
   "originalText": "9. Step 5 and 6: Report and\ninterpretation",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a5-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-a7-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 550,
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
   "seed": 3043,
   "version": 1,
   "versionNonce": 3043,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-a7-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-a5-rec1-p2-a7-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-a7-tex2",
   "type": "text",
   "x": 2652,
   "y": 580.0,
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
   "seed": 3044,
   "version": 1,
   "versionNonce": 3044,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "10. Step 7: Top 10 net-new\nprospects",
   "originalText": "10. Step 7: Top 10 net-new\nprospects",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-a7-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p2-a0-rec1-p2-a1-rec1-arr1",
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
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-a0-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a0-rec1-p2-a1-rec1-tex2",
   "type": "text",
   "x": 2534.8,
   "y": 130.0,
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
   "seed": 3046,
   "version": 1,
   "versionNonce": 3046,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "findings",
   "originalText": "findings",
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
   "id": "arr-p2-a1-rec1-p2-a105-rec1-arr1",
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
     130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-a1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a105-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a1-rec1-p2-a105-rec1-tex2",
   "type": "text",
   "x": 2930.4,
   "y": 130.0,
   "width": 89.2,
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
   "text": "clean CSV",
   "originalText": "clean CSV",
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
   "id": "arr-p2-a105-rec1-p2-a15-rec1-arr1",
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
   "seed": 3049,
   "version": 1,
   "versionNonce": 3049,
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
    "elementId": "p2-a105-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a15-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a15-rec1-p2-a2-rec1-arr1",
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
   "seed": 3050,
   "version": 1,
   "versionNonce": 3050,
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
    "elementId": "p2-a15-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p2-a2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "arr-p2-a2-rec1-p2-a3-rec1-arr1",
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
   "seed": 3051,
   "version": 1,
   "versionNonce": 3051,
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
    "elementId": "p2-a2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a2-rec1-p2-a3-rec1-tex2",
   "type": "text",
   "x": 3317.2,
   "y": 350.0,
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
   "seed": 3052,
   "version": 1,
   "versionNonce": 3052,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "enriched CSV",
   "originalText": "enriched CSV",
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
   "id": "arr-p2-a3-rec1-p2-a35-rec1-arr1",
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
   "seed": 3053,
   "version": 1,
   "versionNonce": 3053,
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
    "elementId": "p2-a3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a35-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a3-rec1-p2-a35-rec1-tex2",
   "type": "text",
   "x": 2921.6,
   "y": 350.0,
   "width": 106.80000000000001,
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
   "seed": 3054,
   "version": 1,
   "versionNonce": 3054,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "gate passed",
   "originalText": "gate passed",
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
   "id": "arr-p2-a35-rec1-p2-a4-rec1-arr1",
   "type": "arrow",
   "x": 2640,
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
   "seed": 3055,
   "version": 1,
   "versionNonce": 3055,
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
    "elementId": "p2-a35-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a35-rec1-p2-a4-rec1-tex2",
   "type": "text",
   "x": 2526.0,
   "y": 350.0,
   "width": 98.0,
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
   "seed": 3056,
   "version": 1,
   "versionNonce": 3056,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "configs ok",
   "originalText": "configs ok",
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
   "id": "arr-p2-a4-rec1-p2-a5-rec1-arr1",
   "type": "arrow",
   "x": 2375.0,
   "y": 430,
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
   "seed": 3057,
   "version": 1,
   "versionNonce": 3057,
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
    "elementId": "p2-a4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p2-a5-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "arr-p2-a5-rec1-p2-a7-rec1-arr1",
   "type": "arrow",
   "x": 2510,
   "y": 600.0,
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
   "seed": 3058,
   "version": 1,
   "versionNonce": 3058,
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
    "elementId": "p2-a5-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-a7-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-a5-rec1-p2-a7-rec1-tex2",
   "type": "text",
   "x": 2539.2,
   "y": 570.0,
   "width": 71.60000000000001,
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
   "seed": 3059,
   "version": 1,
   "versionNonce": 3059,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "signals",
   "originalText": "signals",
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
   "id": "note-59-tex1",
   "type": "text",
   "x": 2240,
   "y": 740,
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
   "seed": 3060,
   "version": 1,
   "versionNonce": 3060,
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
   "y": 900,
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
   "seed": 3061,
   "version": 1,
   "versionNonce": 3061,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "name": "View 3 of 3: Warm-intro campaign review"
  },
  {
   "id": "p3-b0-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 1010,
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
   "seed": 3062,
   "version": 1,
   "versionNonce": 3062,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-b0-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b0-rec1-p3-b1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-b0-tex2",
   "type": "text",
   "x": 2252,
   "y": 1050.0,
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
   "seed": 3063,
   "version": 1,
   "versionNonce": 3063,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1. 1. Rank accounts",
   "originalText": "1. 1. Rank accounts",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-b0-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-b1-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 1010,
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
   "seed": 3064,
   "version": 1,
   "versionNonce": 3064,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-b1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b0-rec1-p3-b1-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b1-rec1-p3-b2-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-b1-tex2",
   "type": "text",
   "x": 2652,
   "y": 1030.0,
   "width": 246,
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
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3065,
   "version": 1,
   "versionNonce": 3065,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "2. 2 to 4. Dedupe contacts,\ngap-fill preview, buying\ncommittees",
   "originalText": "2. 2 to 4. Dedupe contacts,\ngap-fill preview, buying\ncommittees",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-b1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-b2-rec1",
   "type": "rectangle",
   "x": 3040,
   "y": 1010,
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
   "seed": 3066,
   "version": 1,
   "versionNonce": 3066,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-b2-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b1-rec1-p3-b2-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b2-rec1-p3-b3-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-b2-tex2",
   "type": "text",
   "x": 3052,
   "y": 1040.0,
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
   "seed": 3067,
   "version": 1,
   "versionNonce": 3067,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3. 5 and 6. Audit org edges\nand interactions",
   "originalText": "3. 5 and 6. Audit org edges\nand interactions",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-b2-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-b3-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 1010,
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
   "seed": 3068,
   "version": 1,
   "versionNonce": 3068,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-b3-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b2-rec1-p3-b3-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b3-rec1-p3-b4-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-b3-tex2",
   "type": "text",
   "x": 3452,
   "y": 1050.0,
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
   "seed": 3069,
   "version": 1,
   "versionNonce": 3069,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4. 7. Score warm paths",
   "originalText": "4. 7. Score warm paths",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-b3-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-b4-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 1230,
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
   "seed": 3070,
   "version": 1,
   "versionNonce": 3070,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-b4-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-b3-rec1-p3-b4-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-b4-tex2",
   "type": "text",
   "x": 3452,
   "y": 1270.0,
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
   "seed": 3071,
   "version": 1,
   "versionNonce": 3071,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5. 8. Direct outreach queue",
   "originalText": "5. 8. Direct outreach queue",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-b4-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p3-b0-rec1-p3-b1-rec1-arr1",
   "type": "arrow",
   "x": 2510,
   "y": 1060.0,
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
   "seed": 3072,
   "version": 1,
   "versionNonce": 3072,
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
    "elementId": "p3-b0-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-b1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-b1-rec1-p3-b2-rec1-arr1",
   "type": "arrow",
   "x": 2910,
   "y": 1060.0,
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
   "seed": 3073,
   "version": 1,
   "versionNonce": 3073,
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
    "elementId": "p3-b1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-b2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-b2-rec1-p3-b3-rec1-arr1",
   "type": "arrow",
   "x": 3310,
   "y": 1060.0,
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
   "seed": 3074,
   "version": 1,
   "versionNonce": 3074,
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
    "elementId": "p3-b2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-b3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-b3-rec1-p3-b4-rec1-arr1",
   "type": "arrow",
   "x": 3575.0,
   "y": 1110,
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
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3075,
   "version": 1,
   "versionNonce": 3075,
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
    "elementId": "p3-b3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p3-b4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "note-75-tex1",
   "type": "text",
   "x": 2240,
   "y": 1420,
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
   "seed": 3076,
   "version": 1,
   "versionNonce": 3076,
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
