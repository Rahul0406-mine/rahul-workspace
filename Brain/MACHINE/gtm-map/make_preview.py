"""Write a one-file HTML page that draws a built drawing with Excalidraw's own renderer, so it can be opened in the browser pane.
Usage: python make_preview.py <file.excalidraw.md> <out.html>   (loads Excalidraw from unpkg.com)"""
import json, re, sys
sys.path.insert(0, __file__.rsplit("\\", 1)[0] if "\\" in __file__ else ".")
from structure_test import load

els = load(sys.argv[1])
page = """<!doctype html><meta charset="utf-8"><title>preview</title>
<body style="margin:0;background:#fff"><div id="out">rendering...</div>
<script src="https://unpkg.com/react@18.3.1/umd/react.production.min.js"></script>
<script src="https://unpkg.com/react-dom@18.3.1/umd/react-dom.production.min.js"></script>
<script src="https://unpkg.com/@excalidraw/excalidraw@0.17.6/dist/excalidraw.production.min.js"></script>
<script>
const elements = __ELS__;
ExcalidrawLib.exportToSvg({elements, appState:{exportBackground:true, viewBackgroundColor:"#ffffff"}, files:{}}).then(svg=>{
  const o=document.getElementById('out'); o.innerHTML=''; o.appendChild(svg); document.title='done';
}).catch(e=>{document.getElementById('out').textContent='FAIL '+e; document.title='fail';});
</script>"""
open(sys.argv[2], "w", encoding="utf-8").write(page.replace("__ELS__", json.dumps(els)))
print("wrote", sys.argv[2])
