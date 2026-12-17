#!/usr/bin/env python3
"""Build PWA wrapper around the exported dashboard HTML and generate icons.
Run from repo root: python3 tools_build_pwa.py <exported.html>
Icons are generated (not committed as binaries via the connector); the
GitHub Actions workflow regenerates them on deploy.
"""
import pathlib, sys
from PIL import Image, ImageDraw

root = pathlib.Path(__file__).parent
src = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")

head_add = """<meta name="description" content="Dwarkesh Patel YouTube 頻道 220 支公開長影片數據儀表板：觀看、按讚、留言、片長與發布趨勢，可篩選並下載 CSV。" />
<meta name="theme-color" content="#1a56db" />
<link rel="manifest" href="manifest.webmanifest" />
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png" />
<link rel="apple-touch-icon" href="icons/icon-192.png" />
<meta name="mobile-web-app-capable" content="yes" />
<meta name="apple-mobile-web-app-capable" content="yes" />
<meta name="apple-mobile-web-app-status-bar-style" content="default" />
<meta name="apple-mobile-web-app-title" content="Dwarkesh 儀表板" />
"""
src = src.replace('<link rel="icon" href="data:," />', head_add.rstrip(), 1)

body_add = """
<button id="pwa-install" type="button" hidden style="position:fixed;right:16px;bottom:16px;z-index:50;background:#1a56db;color:#fff;border:0;border-radius:999px;padding:12px 18px;font-size:15px;font-weight:700;box-shadow:0 4px 16px rgba(0,0,0,.25);cursor:pointer">安裝 App</button>
<script>
(function(){
  var deferred=null, btn=document.getElementById('pwa-install');
  window.addEventListener('beforeinstallprompt',function(e){
    e.preventDefault(); deferred=e; btn.hidden=false;
  });
  btn.addEventListener('click',function(){
    if(!deferred) return;
    deferred.prompt();
    deferred.userChoice.then(function(){ deferred=null; btn.hidden=true; });
  });
  window.addEventListener('appinstalled',function(){ btn.hidden=true; });
  if('serviceWorker' in navigator){
    window.addEventListener('load',function(){
      navigator.serviceWorker.register('sw.js').catch(function(){});
    });
  }
})();
</script>
"""
assert "</body>" in src
src = src.replace("</body>", body_add + "</body>", 1)
(root / "index.html").write_text(src, encoding="utf-8")

def icon(size, path, maskable=False):
    img = Image.new("RGB", (size, size), (26, 86, 219))
    d = ImageDraw.Draw(img)
    pad = size * (0.22 if maskable else 0.16)
    base = size - pad
    heights = [0.32, 0.55, 0.42, 0.78]
    bw = (size - 2 * pad) / (len(heights) * 1.6)
    x = pad
    for h in heights:
        top = base - h * (size - 2 * pad)
        d.rounded_rectangle([x, top, x + bw, base], radius=bw * 0.25, fill=(255, 255, 255))
        x += bw * 1.6
    img.save(path, "PNG")

(root / "icons").mkdir(exist_ok=True)
icon(192, root / "icons/icon-192.png")
icon(512, root / "icons/icon-512.png")
icon(512, root / "icons/icon-maskable-512.png", maskable=True)
print("index.html", len(src), "bytes; icons written")
