---
excalidraw-plugin: parsed
tags: [excalidraw]
generated: true
---
==Switch to Excalidraw view in the More Options menu of this document.==

# Excalidraw Data

## Text Elements
Extruct gtm-skills: 21 outbound skills that run on the Extruct API, from context file to inbox reply ^note-0-tex1

gtm-skills-extruct / 22 steps, 6 lanes ^centre-tex2

1 Context and find companies / 8 steps / - one global context file / - Hypothesis building: 3 to 7 pains / - Market research / - lookalike, semantic, or deep search / + 4 more ^lane-intake-tex2

2 Enrich, tier, find contacts / 5 steps / - Enrichment design / - List enrichment: scoped runs / - List segmentation: three tiers / - Email search / + 1 more ^lane-qualify-tex2

3 Template and write / 3 steps / - Email prompt building: fixed templates / - a deterministic renderer / - Atomic message: one message ^lane-draft-tex2

4 Review before send / 2 steps / - the skeptical buyer / - Sending checklist and field mapping ^lane-approve-tex2

5 Send / 1 step / - Campaign sending ^lane-send-tex2

6 Replies and learning / 3 steps / - Inbox reply / - Update the context file / - Competitor monitoring ^lane-store-tex2

Solid border = read in the repo. Lanes are my grouping of the steps; details are in the flow file. ^note-22-tex1

1. Context building: one / global context file ^p2-x1-tex2

2. Hypothesis building: 3 to / 7 pains ^p2-x2-tex2

3. Market research ^p2-x3-tex2

4. List building: lookalike, / semantic, or deep search ^p2-x4-tex2

5. Table creation: rows by / domain ^p2-x5-tex2

6. Enrichment design ^p2-y1-tex2

7. List enrichment: scoped / runs ^p2-y2-tex2

8. List segmentation: three / tiers ^p2-y3-tex2

context ^arr-p2-x1-rec1-p2-x2-rec1-tex2

unclear pain ^arr-p2-x2-rec1-p2-x3-rec1-tex2

findings ^arr-p2-x3-rec1-p2-x4-rec1-tex2

table ^arr-p2-x5-rec1-p2-y1-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-51-tex1

1. People search ^p3-x7-tex2

2. Email search ^p3-y4-tex2

3. Email verification ^p3-y5-tex2

4. Email prompt building: / fixed templates ^p3-z1-tex2

5. Email generation: a / deterministic renderer ^p3-z2-tex2

6. Email response simulation: / the skeptical buyer ^p3-g1-tex2

7. Sending checklist and / field mapping ^p3-g2-tex2

8. Campaign sending ^p3-s1-tex2

people ^arr-p3-x7-rec1-p3-y4-rec1-tex2

emails ^arr-p3-y4-rec1-p3-y5-rec1-tex2

verified ^arr-p3-y5-rec1-p3-z1-rec1-tex2

reviewed ^arr-p3-g1-rec1-p3-g2-rec1-tex2

confirmed ^arr-p3-g2-rec1-p3-s1-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-83-tex1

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
   "text": "Extruct gtm-skills: 21 outbound skills that run on the Extruct API, from context file to inbox reply",
   "originalText": "Extruct gtm-skills: 21 outbound skills that run on the Extruct API, from context file to inbox reply",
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
   "name": "View 1 of 3: the repo by stage (22 steps in 6 lanes)"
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
   "text": "gtm-skills-extruct\n22 steps, 6 lanes",
   "originalText": "gtm-skills-extruct\n22 steps, 6 lanes",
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
   "text": "1 Context and find companies\n8 steps\n- one global context file\n- Hypothesis building: 3 to 7 pains\n- Market research\n- lookalike, semantic, or deep search\n+ 4 more",
   "originalText": "1 Context and find companies\n8 steps\n- one global context file\n- Hypothesis building: 3 to 7 pains\n- Market research\n- lookalike, semantic, or deep search\n+ 4 more",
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
   "text": "2 Enrich, tier, find contacts\n5 steps\n- Enrichment design\n- List enrichment: scoped runs\n- List segmentation: three tiers\n- Email search\n+ 1 more",
   "originalText": "2 Enrich, tier, find contacts\n5 steps\n- Enrichment design\n- List enrichment: scoped runs\n- List segmentation: three tiers\n- Email search\n+ 1 more",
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
   "text": "3 Template and write\n3 steps\n- Email prompt building: fixed templates\n- a deterministic renderer\n- Atomic message: one message",
   "originalText": "3 Template and write\n3 steps\n- Email prompt building: fixed templates\n- a deterministic renderer\n- Atomic message: one message",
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
   "text": "4 Review before send\n2 steps\n- the skeptical buyer\n- Sending checklist and field mapping",
   "originalText": "4 Review before send\n2 steps\n- the skeptical buyer\n- Sending checklist and field mapping",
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
   "height": 185.0,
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
     -185.0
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
   "text": "5 Send\n1 step\n- Campaign sending",
   "originalText": "5 Send\n1 step\n- Campaign sending",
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
   "height": 48.0,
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
     -48.0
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
   "height": 126,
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
   "seed": 3021,
   "version": 1,
   "versionNonce": 3021,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "6 Replies and learning\n3 steps\n- Inbox reply\n- Update the context file\n- Competitor monitoring",
   "originalText": "6 Replies and learning\n3 steps\n- Inbox reply\n- Update the context file\n- Competitor monitoring",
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
   "name": "View 2 of 3: Find and tier companies"
  },
  {
   "id": "p2-x1-rec1",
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
     "id": "p2-x1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x1-rec1-p2-x2-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-x1-tex2",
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
   "text": "1. Context building: one\nglobal context file",
   "originalText": "1. Context building: one\nglobal context file",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-x1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-x2-rec1",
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
     "id": "p2-x2-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x1-rec1-p2-x2-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x2-rec1-p2-x3-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-x2-tex2",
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
   "text": "2. Hypothesis building: 3 to\n7 pains",
   "originalText": "2. Hypothesis building: 3 to\n7 pains",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-x2-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-x3-rec1",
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
     "id": "p2-x3-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x2-rec1-p2-x3-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x3-rec1-p2-x4-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-x3-tex2",
   "type": "text",
   "x": 3052,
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
   "seed": 3030,
   "version": 1,
   "versionNonce": 3030,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3. Market research",
   "originalText": "3. Market research",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-x3-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-x4-rec1",
   "type": "rectangle",
   "x": 3440,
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
   "seed": 3031,
   "version": 1,
   "versionNonce": 3031,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-x4-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x3-rec1-p2-x4-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x4-rec1-p2-x5-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-x4-tex2",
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
   "text": "4. List building: lookalike,\nsemantic, or deep search",
   "originalText": "4. List building: lookalike,\nsemantic, or deep search",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-x4-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-x5-rec1",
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
   "strokeStyle": "dashed",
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
     "id": "p2-x5-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x4-rec1-p2-x5-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x5-rec1-p2-y1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-x5-tex2",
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
   "text": "5. Table creation: rows by\ndomain",
   "originalText": "5. Table creation: rows by\ndomain",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-x5-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-y1-rec1",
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
     "id": "p2-y1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-x5-rec1-p2-y1-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-y1-rec1-p2-y2-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-y1-tex2",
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
   "text": "6. Enrichment design",
   "originalText": "6. Enrichment design",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-y1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-y2-rec1",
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
     "id": "p2-y2-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-y1-rec1-p2-y2-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-y2-rec1-p2-y3-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-y2-tex2",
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
   "text": "7. List enrichment: scoped\nruns",
   "originalText": "7. List enrichment: scoped\nruns",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-y2-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-y3-rec1",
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
     "id": "p2-y3-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-y2-rec1-p2-y3-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-y3-tex2",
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
   "text": "8. List segmentation: three\ntiers",
   "originalText": "8. List segmentation: three\ntiers",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-y3-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p2-x1-rec1-p2-x2-rec1-arr1",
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
   "seed": 3041,
   "version": 1,
   "versionNonce": 3041,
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
    "elementId": "p2-x1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-x2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-x1-rec1-p2-x2-rec1-tex2",
   "type": "text",
   "x": 2539.2,
   "y": 130.0,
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
   "seed": 3042,
   "version": 1,
   "versionNonce": 3042,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "context",
   "originalText": "context",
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
   "id": "arr-p2-x2-rec1-p2-x3-rec1-arr1",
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
    "elementId": "p2-x2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-x3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-x2-rec1-p2-x3-rec1-tex2",
   "type": "text",
   "x": 2917.2,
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
   "seed": 3044,
   "version": 1,
   "versionNonce": 3044,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "unclear pain",
   "originalText": "unclear pain",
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
   "id": "arr-p2-x3-rec1-p2-x4-rec1-arr1",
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
    "elementId": "p2-x3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-x4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-x3-rec1-p2-x4-rec1-tex2",
   "type": "text",
   "x": 3334.8,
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
   "id": "arr-p2-x4-rec1-p2-x5-rec1-arr1",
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
     0.0,
     120
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-x4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p2-x5-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "arr-p2-x5-rec1-p2-y1-rec1-arr1",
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
   "seed": 3048,
   "version": 1,
   "versionNonce": 3048,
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
    "elementId": "p2-x5-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-y1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-x5-rec1-p2-y1-rec1-tex2",
   "type": "text",
   "x": 3348.0,
   "y": 350.0,
   "width": 54.0,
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
   "seed": 3049,
   "version": 1,
   "versionNonce": 3049,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "table",
   "originalText": "table",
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
   "id": "arr-p2-y1-rec1-p2-y2-rec1-arr1",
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
     -130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-y1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-y2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-y2-rec1-p2-y3-rec1-arr1",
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
    "elementId": "p2-y2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-y3-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "note-51-tex1",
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
   "seed": 3052,
   "version": 1,
   "versionNonce": 3052,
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
   "seed": 3053,
   "version": 1,
   "versionNonce": 3053,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "name": "View 3 of 3: Contacts to send"
  },
  {
   "id": "p3-x7-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 790,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#e7f5ff",
   "fillStyle": "solid",
   "strokeWidth": 2,
   "strokeStyle": "dashed",
   "roughness": 0,
   "opacity": 100,
   "groupIds": [],
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3054,
   "version": 1,
   "versionNonce": 3054,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-x7-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-x7-rec1-p3-y4-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-x7-tex2",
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
   "seed": 3055,
   "version": 1,
   "versionNonce": 3055,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1. People search",
   "originalText": "1. People search",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-x7-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-y4-rec1",
   "type": "rectangle",
   "x": 2640,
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
   "seed": 3056,
   "version": 1,
   "versionNonce": 3056,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-y4-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-x7-rec1-p3-y4-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-y4-rec1-p3-y5-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-y4-tex2",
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
   "seed": 3057,
   "version": 1,
   "versionNonce": 3057,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "2. Email search",
   "originalText": "2. Email search",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-y4-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-y5-rec1",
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
   "seed": 3058,
   "version": 1,
   "versionNonce": 3058,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-y5-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-y4-rec1-p3-y5-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-y5-rec1-p3-z1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-y5-tex2",
   "type": "text",
   "x": 3052,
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
   "seed": 3059,
   "version": 1,
   "versionNonce": 3059,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3. Email verification",
   "originalText": "3. Email verification",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-y5-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-z1-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 790,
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
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3060,
   "version": 1,
   "versionNonce": 3060,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-z1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-y5-rec1-p3-z1-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-z1-rec1-p3-z2-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-z1-tex2",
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
   "seed": 3061,
   "version": 1,
   "versionNonce": 3061,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4. Email prompt building:\nfixed templates",
   "originalText": "4. Email prompt building:\nfixed templates",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-z1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-z2-rec1",
   "type": "rectangle",
   "x": 3440,
   "y": 1010,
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
     "id": "p3-z2-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-z1-rec1-p3-z2-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-z2-rec1-p3-g1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-z2-tex2",
   "type": "text",
   "x": 3452,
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
   "seed": 3063,
   "version": 1,
   "versionNonce": 3063,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5. Email generation: a\ndeterministic renderer",
   "originalText": "5. Email generation: a\ndeterministic renderer",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-z2-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-g1-rec1",
   "type": "rectangle",
   "x": 3040,
   "y": 1010,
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
     "id": "p3-g1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-z2-rec1-p3-g1-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-g1-rec1-p3-g2-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-g1-tex2",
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
   "seed": 3065,
   "version": 1,
   "versionNonce": 3065,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "6. Email response simulation:\nthe skeptical buyer",
   "originalText": "6. Email response simulation:\nthe skeptical buyer",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-g1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-g1-dia3",
   "type": "diamond",
   "x": 3270,
   "y": 976,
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
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3066,
   "version": 1,
   "versionNonce": 3066,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-g2-rec1",
   "type": "rectangle",
   "x": 2640,
   "y": 1010,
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
   "frameId": "frame-View 3-fra1",
   "roundness": {
    "type": 3
   },
   "seed": 3067,
   "version": 1,
   "versionNonce": 3067,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-g2-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-g1-rec1-p3-g2-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-g2-rec1-p3-s1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-g2-tex2",
   "type": "text",
   "x": 2652,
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
   "seed": 3068,
   "version": 1,
   "versionNonce": 3068,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "7. Sending checklist and\nfield mapping",
   "originalText": "7. Sending checklist and\nfield mapping",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-g2-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-g2-dia3",
   "type": "diamond",
   "x": 2870,
   "y": 976,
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
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3069,
   "version": 1,
   "versionNonce": 3069,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-s1-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 1010,
   "width": 270,
   "height": 100,
   "angle": 0,
   "strokeColor": "#1e1e1e",
   "backgroundColor": "#f3d9fa",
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
     "id": "p3-s1-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-g2-rec1-p3-s1-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-s1-tex2",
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
   "seed": 3071,
   "version": 1,
   "versionNonce": 3071,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "8. Campaign sending",
   "originalText": "8. Campaign sending",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-s1-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p3-x7-rec1-p3-y4-rec1-arr1",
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
    "elementId": "p3-x7-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-y4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-x7-rec1-p3-y4-rec1-tex2",
   "type": "text",
   "x": 2543.6,
   "y": 810.0,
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
   "text": "people",
   "originalText": "people",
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
   "id": "arr-p3-y4-rec1-p3-y5-rec1-arr1",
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
    "elementId": "p3-y4-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-y5-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-y4-rec1-p3-y5-rec1-tex2",
   "type": "text",
   "x": 2943.6,
   "y": 810.0,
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
   "text": "emails",
   "originalText": "emails",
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
   "id": "arr-p3-y5-rec1-p3-z1-rec1-arr1",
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
   "seed": 3076,
   "version": 1,
   "versionNonce": 3076,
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
    "elementId": "p3-y5-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-z1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-y5-rec1-p3-z1-rec1-tex2",
   "type": "text",
   "x": 3334.8,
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
   "seed": 3077,
   "version": 1,
   "versionNonce": 3077,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "verified",
   "originalText": "verified",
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
   "id": "arr-p3-z1-rec1-p3-z2-rec1-arr1",
   "type": "arrow",
   "x": 3575.0,
   "y": 890,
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
   "seed": 3078,
   "version": 1,
   "versionNonce": 3078,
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
    "elementId": "p3-z1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p3-z2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "arr-p3-z2-rec1-p3-g1-rec1-arr1",
   "type": "arrow",
   "x": 3440,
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
   "seed": 3079,
   "version": 1,
   "versionNonce": 3079,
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
    "elementId": "p3-z2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-g1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-g1-rec1-p3-g2-rec1-arr1",
   "type": "arrow",
   "x": 3040,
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
   "seed": 3080,
   "version": 1,
   "versionNonce": 3080,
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
    "elementId": "p3-g1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-g2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-g1-rec1-p3-g2-rec1-tex2",
   "type": "text",
   "x": 2934.8,
   "y": 1030.0,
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
   "seed": 3081,
   "version": 1,
   "versionNonce": 3081,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "reviewed",
   "originalText": "reviewed",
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
   "id": "arr-p3-g2-rec1-p3-s1-rec1-arr1",
   "type": "arrow",
   "x": 2640,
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
   "seed": 3082,
   "version": 1,
   "versionNonce": 3082,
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
    "elementId": "p3-g2-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-s1-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-g2-rec1-p3-s1-rec1-tex2",
   "type": "text",
   "x": 2530.4,
   "y": 1030.0,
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
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3083,
   "version": 1,
   "versionNonce": 3083,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "confirmed",
   "originalText": "confirmed",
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
   "id": "note-83-tex1",
   "type": "text",
   "x": 2240,
   "y": 1200,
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
   "seed": 3084,
   "version": 1,
   "versionNonce": 3084,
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
