import http.server,threading,functools,os,sys
from playwright.sync_api import sync_playwright
ROOT='/home/claude/dorf'
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
H.extensions_map['.js']='text/javascript'
def serve(port=8123):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',port),functools.partial(H,directory=ROOT));threading.Thread(target=s.serve_forever,daemon=True).start()
def page(p,w=1280,h=720,**k):
    b=p.chromium.launch(args=['--enable-precise-memory-info','--js-flags=--expose-gc','--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']);c=b.new_context(viewport={'width':w,'height':h},**k);g=c.new_page()
    g.route('https://cdn.jsdelivr.net/npm/three@0.170.0/**',lambda r:r.fulfill(path=ROOT+'/node_modules/three'+r.request.url.split('@0.170.0')[1],content_type='text/javascript'))
    g.route('**/fonts.g*/**',lambda r:r.abort());seen=set()
    def L(m):
        t=m.text[:1500]
        if m.type in('error','warning') and t not in seen and 'ERR_FAILED' not in t and 'GPU stall' not in t:seen.add(t);print('['+m.type+']',t)
    g.on('console',L);g.on('pageerror',lambda e:print('[pageerror]',(e.stack or str(e))[:700]));return b,g
