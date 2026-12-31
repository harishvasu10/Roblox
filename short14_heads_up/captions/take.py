# copies downloaded pieces to /tmp/f/p_XXXXX.mp4 by size (list "name size" on stdin)
import sys,glob,os,shutil
sz={}
for f in sorted(glob.glob('/tmp/claude-tool-results/*/mcp-claude-artifacts-blob-*.mp4'),key=os.path.getmtime): sz[os.path.getsize(f)]=f
for l in sys.stdin:
    n,s=l.split(); s=int(s); print(n,'ok' if s in sz else 'MISSING')
    if s in sz: shutil.copy(sz[s],'/tmp/f/'+n)
