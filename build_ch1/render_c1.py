import sys,subprocess; sys.path.insert(0,'/home/claude/build_c1')
import ov_c1
from cfg_c1 import TOTAL
A=ov_c1.load(); FPS=30; n=int(TOTAL*FPS)
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgba','-s','1920x1080','-r','30','-i','-','-c:v','ffv1','-pix_fmt','bgra','/home/claude/work/outc1/overlay.mkv'],stdin=subprocess.PIPE)
for i in range(n):
    p.stdin.write(ov_c1.render(i/FPS,A).tobytes())
    if i%300==0: print(i,n,flush=True)
p.stdin.close(); p.wait(); print('overlay done')
