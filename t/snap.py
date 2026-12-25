import re
s=open('leck.py').read()
s=s.replace("    b.close()","""    c=g.context.new_cdp_session(g);out=open('/tmp/h.heapsnapshot','w');c.on('HeapProfiler.addHeapSnapshotChunk',lambda e:out.write(e['chunk']));c.send('HeapProfiler.enable');c.send('HeapProfiler.takeHeapSnapshot',{'reportProgress':False});g.wait_for_timeout(1000);out.close()
    print(g.evaluate("()=>JSON.stringify({lost:V.r.getContext().isContextLost(),ch:V.root.children.length,calls:V.r.info.render.calls,sp:V.spaeter?.length})"))
    b.close()""")
exec(s)
