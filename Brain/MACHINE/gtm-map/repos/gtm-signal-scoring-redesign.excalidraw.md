---
excalidraw-plugin: parsed
tags: [excalidraw]
generated: true
---
==Switch to Excalidraw view in the More Options menu of this document.==

# Excalidraw Data

## Text Elements
gtm-signal-scoring, reply to approved send ^note-0-tex1

gtm-signal-scoring / 17 steps, 6 lanes ^centre-tex2

1 Intake / 4 steps / - Ingest reply / - Poll SmartLead replies / - Process events / - Inbound lead form ^lane-in-tex2

2 Qualify and score / 5 steps / - Qualify lead / - Ideal customer profile score / - Routing canvas (form leads) / - Account score / + 1 more ^lane-score-tex2

3 Draft / 1 step / - Draft reply ^lane-draft-tex2

4 Human approval / 4 steps / - Post to Slack / - Human decision / - Undo send / - Bump stale drafts ^lane-approve-tex2

5 Send / 2 steps / - Undo-send queue / - Send sweeper ^lane-send-tex2

6 Customer system sync / 1 step / - Sync Attio ^lane-sync-tex2

Solid border = read in the repo. Lanes are my grouping of the steps; details are in the flow file. ^note-22-tex1

1. Ingest reply ^p2-ingest-tex2

2. Poll SmartLead replies ^p2-poll-tex2

3. Process events ^p2-process-tex2

4. Draft reply ^p2-draft-tex2

5. Post to Slack ^p2-slack-tex2

6. Human decision ^p2-gate-tex2

7. Undo-send queue ^p2-queue-tex2

8. Send sweeper ^p2-sweep-tex2

buttons ^arr-p2-slack-rec1-p2-gate-rec1-tex2

approve ^arr-p2-gate-rec1-p2-queue-rec1-tex2

queued row ^arr-p2-queue-rec1-p2-sweep-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-52-tex1

1. Inbound lead form ^p3-inbound-tex2

2. Routing canvas (form / leads) ^p3-canvas-tex2

3. Qualify lead ^p3-qualify-tex2

4. Ideal customer profile / score ^p3-score-tex2

5. Route lead ^p3-route-tex2

saved lead ^arr-p3-inbound-rec1-p3-canvas-rec1-tex2

Red box and diamond = human approval. Dashed border = inferred. Order is the pipeline's step list. ^note-69-tex1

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
   "text": "gtm-signal-scoring, reply to approved send",
   "originalText": "gtm-signal-scoring, reply to approved send",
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
   "name": "View 1 of 3: the repo by stage (17 steps in 6 lanes)"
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
     "id": "arr-centre-rec1-lane-in-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-score-rec1-arr1"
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
     "id": "arr-centre-rec1-lane-sync-rec1-arr1"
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
   "text": "gtm-signal-scoring\n17 steps, 6 lanes",
   "originalText": "gtm-signal-scoring\n17 steps, 6 lanes",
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
   "id": "lane-in-rec1",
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
     "id": "lane-in-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-in-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-in-tex2",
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
   "text": "1 Intake\n4 steps\n- Ingest reply\n- Poll SmartLead replies\n- Process events\n- Inbound lead form",
   "originalText": "1 Intake\n4 steps\n- Ingest reply\n- Poll SmartLead replies\n- Process events\n- Inbound lead form",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-in-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-in-rec1-arr1",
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
    "elementId": "lane-in-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "lane-score-rec1",
   "type": "rectangle",
   "x": 50,
   "y": 296,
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
     "id": "lane-score-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-score-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-score-tex2",
   "type": "text",
   "x": 62,
   "y": 309.0,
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
   "text": "2 Qualify and score\n5 steps\n- Qualify lead\n- Ideal customer profile score\n- Routing canvas (form leads)\n- Account score\n+ 1 more",
   "originalText": "2 Qualify and score\n5 steps\n- Qualify lead\n- Ideal customer profile score\n- Routing canvas (form leads)\n- Account score\n+ 1 more",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-score-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-score-rec1-arr1",
   "type": "arrow",
   "x": 730.0,
   "y": 317.0,
   "width": 120.0,
   "height": 62.0,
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
     62.0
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
    "elementId": "lane-score-rec1",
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
   "y": 522,
   "width": 560,
   "height": 86,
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
   "y": 535.0,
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
   "seed": 3012,
   "version": 1,
   "versionNonce": 3012,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3 Draft\n1 step\n- Draft reply",
   "originalText": "3 Draft\n1 step\n- Draft reply",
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
   "height": 229.0,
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
     229.0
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
   "height": 146,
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
   "seed": 3015,
   "version": 1,
   "versionNonce": 3015,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4 Human approval\n4 steps\n- Post to Slack\n- Human decision\n- Undo send\n- Bump stale drafts",
   "originalText": "4 Human approval\n4 steps\n- Post to Slack\n- Human decision\n- Undo send\n- Bump stale drafts",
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
   "y": 296,
   "width": 560,
   "height": 106,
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
   "y": 309.0,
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
   "seed": 3018,
   "version": 1,
   "versionNonce": 3018,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5 Send\n2 steps\n- Undo-send queue\n- Send sweeper",
   "originalText": "5 Send\n2 steps\n- Undo-send queue\n- Send sweeper",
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
   "height": 32.0,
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
     32.0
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
   "id": "lane-sync-rec1",
   "type": "rectangle",
   "x": 1290,
   "y": 462,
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
     "id": "lane-sync-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-centre-rec1-lane-sync-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "lane-sync-tex2",
   "type": "text",
   "x": 1302,
   "y": 475.0,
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
   "text": "6 Customer system sync\n1 step\n- Sync Attio",
   "originalText": "6 Customer system sync\n1 step\n- Sync Attio",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "lane-sync-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-centre-rec1-lane-sync-rec1-arr1",
   "type": "arrow",
   "x": 1170.0,
   "y": 336.0,
   "width": 120.0,
   "height": 169.0,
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
     169.0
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
    "elementId": "lane-sync-rec1",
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
   "name": "View 2 of 3: Reply handling"
  },
  {
   "id": "p2-ingest-rec1",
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
     "id": "p2-ingest-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-ingest-rec1-p2-poll-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-ingest-tex2",
   "type": "text",
   "x": 2252,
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
   "seed": 3026,
   "version": 1,
   "versionNonce": 3026,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1. Ingest reply",
   "originalText": "1. Ingest reply",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-ingest-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-poll-rec1",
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
     "id": "p2-poll-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-ingest-rec1-p2-poll-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-poll-rec1-p2-process-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-poll-tex2",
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
   "text": "2. Poll SmartLead replies",
   "originalText": "2. Poll SmartLead replies",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-poll-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-process-rec1",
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
     "id": "p2-process-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-poll-rec1-p2-process-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-process-rec1-p2-draft-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-process-tex2",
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
   "text": "3. Process events",
   "originalText": "3. Process events",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-process-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-draft-rec1",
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
     "id": "p2-draft-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-process-rec1-p2-draft-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-draft-rec1-p2-slack-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-draft-tex2",
   "type": "text",
   "x": 3452,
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
   "seed": 3032,
   "version": 1,
   "versionNonce": 3032,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4. Draft reply",
   "originalText": "4. Draft reply",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-draft-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-slack-rec1",
   "type": "rectangle",
   "x": 3440,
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
   "seed": 3033,
   "version": 1,
   "versionNonce": 3033,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-slack-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-draft-rec1-p2-slack-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-slack-rec1-p2-gate-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-slack-tex2",
   "type": "text",
   "x": 3452,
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
   "seed": 3034,
   "version": 1,
   "versionNonce": 3034,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5. Post to Slack",
   "originalText": "5. Post to Slack",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-slack-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-slack-dia3",
   "type": "diamond",
   "x": 3670,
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
   "seed": 3035,
   "version": 1,
   "versionNonce": 3035,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-gate-rec1",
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
   "seed": 3036,
   "version": 1,
   "versionNonce": 3036,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p2-gate-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-slack-rec1-p2-gate-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-gate-rec1-p2-queue-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-gate-tex2",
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
   "seed": 3037,
   "version": 1,
   "versionNonce": 3037,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "6. Human decision",
   "originalText": "6. Human decision",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-gate-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-gate-dia3",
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
   "seed": 3038,
   "version": 1,
   "versionNonce": 3038,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-queue-rec1",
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
     "id": "p2-queue-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-gate-rec1-p2-queue-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p2-queue-rec1-p2-sweep-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-queue-tex2",
   "type": "text",
   "x": 2652,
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
   "seed": 3040,
   "version": 1,
   "versionNonce": 3040,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "7. Undo-send queue",
   "originalText": "7. Undo-send queue",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-queue-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p2-sweep-rec1",
   "type": "rectangle",
   "x": 2240,
   "y": 330,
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
     "id": "p2-sweep-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p2-queue-rec1-p2-sweep-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p2-sweep-tex2",
   "type": "text",
   "x": 2252,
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
   "seed": 3042,
   "version": 1,
   "versionNonce": 3042,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "8. Send sweeper",
   "originalText": "8. Send sweeper",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p2-sweep-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p2-ingest-rec1-p2-poll-rec1-arr1",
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
    "elementId": "p2-ingest-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-poll-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-poll-rec1-p2-process-rec1-arr1",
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
   "seed": 3044,
   "version": 1,
   "versionNonce": 3044,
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
    "elementId": "p2-poll-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-process-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-process-rec1-p2-draft-rec1-arr1",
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
    "elementId": "p2-process-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-draft-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-draft-rec1-p2-slack-rec1-arr1",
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
     0.0,
     120
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-draft-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p2-slack-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "arr-p2-slack-rec1-p2-gate-rec1-arr1",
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
    "elementId": "p2-slack-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-gate-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-slack-rec1-p2-gate-rec1-tex2",
   "type": "text",
   "x": 3339.2,
   "y": 350.0,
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
   "seed": 3048,
   "version": 1,
   "versionNonce": 3048,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "buttons",
   "originalText": "buttons",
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
   "id": "arr-p2-gate-rec1-p2-queue-rec1-arr1",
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
     -130,
     0.0
    ]
   ],
   "lastCommittedPoint": null,
   "startArrowhead": null,
   "endArrowhead": "arrow",
   "startBinding": {
    "elementId": "p2-gate-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-queue-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-gate-rec1-p2-queue-rec1-tex2",
   "type": "text",
   "x": 2939.2,
   "y": 350.0,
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
   "seed": 3050,
   "version": 1,
   "versionNonce": 3050,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "approve",
   "originalText": "approve",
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
   "id": "arr-p2-queue-rec1-p2-sweep-rec1-arr1",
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
    "elementId": "p2-queue-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p2-sweep-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   }
  },
  {
   "id": "arr-p2-queue-rec1-p2-sweep-rec1-tex2",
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
   "seed": 3052,
   "version": 1,
   "versionNonce": 3052,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "queued row",
   "originalText": "queued row",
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
   "id": "note-52-tex1",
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
   "seed": 3053,
   "version": 1,
   "versionNonce": 3053,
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
   "seed": 3054,
   "version": 1,
   "versionNonce": 3054,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "name": "View 3 of 3: Inbound lead"
  },
  {
   "id": "p3-inbound-rec1",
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
     "id": "p3-inbound-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-inbound-rec1-p3-canvas-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-inbound-tex2",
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
   "seed": 3056,
   "version": 1,
   "versionNonce": 3056,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "1. Inbound lead form",
   "originalText": "1. Inbound lead form",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-inbound-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-canvas-rec1",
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
   "seed": 3057,
   "version": 1,
   "versionNonce": 3057,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-canvas-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-inbound-rec1-p3-canvas-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-canvas-rec1-p3-qualify-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-canvas-tex2",
   "type": "text",
   "x": 2652,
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
   "text": "2. Routing canvas (form\nleads)",
   "originalText": "2. Routing canvas (form\nleads)",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-canvas-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "p3-qualify-rec1",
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
   "seed": 3059,
   "version": 1,
   "versionNonce": 3059,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-qualify-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-canvas-rec1-p3-qualify-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-qualify-rec1-p3-score-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-qualify-tex2",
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
   "seed": 3060,
   "version": 1,
   "versionNonce": 3060,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "3. Qualify lead",
   "originalText": "3. Qualify lead",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-qualify-rec1",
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
   "seed": 3061,
   "version": 1,
   "versionNonce": 3061,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-score-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-qualify-rec1-p3-score-rec1-arr1"
    },
    {
     "type": "arrow",
     "id": "arr-p3-score-rec1-p3-route-rec1-arr1"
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
   "seed": 3062,
   "version": 1,
   "versionNonce": 3062,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "4. Ideal customer profile\nscore",
   "originalText": "4. Ideal customer profile\nscore",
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
   "id": "p3-route-rec1",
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
   "seed": 3063,
   "version": 1,
   "versionNonce": 3063,
   "isDeleted": false,
   "boundElements": [
    {
     "type": "text",
     "id": "p3-route-tex2"
    },
    {
     "type": "arrow",
     "id": "arr-p3-score-rec1-p3-route-rec1-arr1"
    }
   ],
   "updated": 1,
   "link": null,
   "locked": false
  },
  {
   "id": "p3-route-tex2",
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
   "seed": 3064,
   "version": 1,
   "versionNonce": 3064,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "5. Route lead",
   "originalText": "5. Route lead",
   "fontSize": 16,
   "fontFamily": 2,
   "textAlign": "center",
   "verticalAlign": "middle",
   "containerId": "p3-route-rec1",
   "lineHeight": 1.25,
   "baseline": 16,
   "autoResize": true
  },
  {
   "id": "arr-p3-inbound-rec1-p3-canvas-rec1-arr1",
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
   "seed": 3065,
   "version": 1,
   "versionNonce": 3065,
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
    "elementId": "p3-inbound-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-canvas-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-inbound-rec1-p3-canvas-rec1-tex2",
   "type": "text",
   "x": 2526.0,
   "y": 810.0,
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
   "frameId": "frame-View 3-fra1",
   "roundness": null,
   "seed": 3066,
   "version": 1,
   "versionNonce": 3066,
   "isDeleted": false,
   "boundElements": [],
   "updated": 1,
   "link": null,
   "locked": false,
   "text": "saved lead",
   "originalText": "saved lead",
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
   "id": "arr-p3-canvas-rec1-p3-qualify-rec1-arr1",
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
   "seed": 3067,
   "version": 1,
   "versionNonce": 3067,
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
    "elementId": "p3-canvas-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     1,
     0.5
    ]
   },
   "endBinding": {
    "elementId": "p3-qualify-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0,
     0.5
    ]
   }
  },
  {
   "id": "arr-p3-qualify-rec1-p3-score-rec1-arr1",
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
   "seed": 3068,
   "version": 1,
   "versionNonce": 3068,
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
    "elementId": "p3-qualify-rec1",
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
   "id": "arr-p3-score-rec1-p3-route-rec1-arr1",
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
   "seed": 3069,
   "version": 1,
   "versionNonce": 3069,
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
    "elementId": "p3-score-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     1
    ]
   },
   "endBinding": {
    "elementId": "p3-route-rec1",
    "focus": 0,
    "gap": 1,
    "fixedPoint": [
     0.5,
     0
    ]
   }
  },
  {
   "id": "note-69-tex1",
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
   "seed": 3070,
   "version": 1,
   "versionNonce": 3070,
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
