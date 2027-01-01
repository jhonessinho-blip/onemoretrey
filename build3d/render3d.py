# python3 render3d.py EP still b1:.5 12.3 ...     -> s_*.jpg + folha sheet.jpg
# python3 render3d.py EP events                   -> EP_ev.json (sons)
# python3 render3d.py EP seg i n                  -> EP_v{i}.mp4 (parte i de n)
import sys,base64,subprocess,json,time,os,http.server,threading,functools
from playwright.sync_api import sync_playwright
here=os.path.dirname(os.path.abspath(__file__));os.chdir(here)
class Hd(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Hd,directory=here));threading.Thread(target=sv.serve_forever,daemon=True).start()
ep,mode,ar=sys.argv[1],sys.argv[2],sys.argv[3:]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--use-gl=angle'])
    pg=b.new_page();pg.on('pageerror',lambda e:print('ERRO',e));pg.on('console',lambda m:print('C',m.text[:400]) if m.type=='error' else None)
    pg.goto(f'http://127.0.0.1:{sv.server_port}/index.html?ep={ep}');pg.wait_for_function('window.ready',timeout=60000)
    fr=lambda t:base64.b64decode(pg.evaluate("t=>{draw(t);return document.getElementById('o').toDataURL('image/jpeg',.93).split(',')[1]}",t))
    if mode=='events':json.dump(pg.evaluate('EVENTS()'),open(ep+'_ev.json','w'))
    elif mode=='still':
        seg=pg.evaluate('SEG');fs=[]
        for a in ar:
            m=a.split(':');t=seg[m[0]][1]+(seg[m[0]][2]-seg[m[0]][1])*float(m[1]) if len(m)>1 else float(a)
            f=f"s_{a.replace(':','_')}.jpg";open(f,'wb').write(fr(t));fs.append(f)
        n=len(fs);r=(n+5)//6;cmd=['ffmpeg','-y','-loglevel','error']
        for f in fs:cmd+=['-i',f]
        fl=''.join(f'[{i}]scale=340:-1[a{i}];' for i in range(n))+''.join(f'[a{i}]' for i in range(n))+(f'xstack=inputs={n}:layout='+'|'.join(f'{(i%6)*340}_{(i//6)*604}' for i in range(n))+':fill=black' if n>1 else 'null')
        subprocess.run(cmd+['-filter_complex',fl,'sheet.jpg'],check=True);print('ok sheet.jpg')
    else:
        i,n=int(ar[0]),int(ar[1]);N=int(pg.evaluate('DUR')*30);out=f'{ep}_v{i}.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-vf','scale=1080:1920:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','veryfast','-r','30','tmp_'+out],stdin=subprocess.PIPE)
        for f in range(N*i//n,N*(i+1)//n):
            ff.stdin.write(fr(f/30))
            if f%60==0:print(out,f,N,flush=True)
        ff.stdin.close()
        if ff.wait()==0:os.rename('tmp_'+out,out);print('ok',out)
    b.close()
