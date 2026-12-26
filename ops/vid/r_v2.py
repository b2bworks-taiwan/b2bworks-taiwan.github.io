import base64,subprocess,sys,numpy as np,wave
from playwright.sync_api import sync_playwright
n,m=sys.argv[1],sys.argv[2]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('ERR',e));g.goto(f'file:///home/claude/yt/{n}.html');g.wait_for_timeout(400);g.evaluate('document.fonts.ready');fr=lambda t:base64.b64decode(g.evaluate('t=>setT(t)',t))
    if m=='s':
        ts=[float(v) for v in sys.argv[3].split(',')]
        for i,t in enumerate(ts):open(f'/tmp/{n}{i}.jpg','wb').write(fr(t))
        subprocess.run(f'ffmpeg -v error -y -i /tmp/{n}%d.jpg -vf scale=360:-1,tile={len(ts)//2}x2 -frames:v 1 /tmp/{n}.jpg',shell=True,check=True)
    else:
        L=g.evaluate('LEN');H=g.evaluate('HITS');S=g.evaluate('window.SHAKE||null');sr=44100;t=np.arange(int(L*sr))/sr;a=np.zeros_like(t)
        for k in np.arange(0,L,.5):u=t-k;a+=np.where((u>=0)&(u<.3),.32*np.sin(2*np.pi*(48*u+9*(1-np.exp(-u*30))))*np.exp(-13*np.clip(u,0,1)),0)
        R=np.random.default_rng(1).normal(size=len(t))
        for k in np.arange(.25,L,.5):u=t-k;a+=np.where((u>=0)&(u<.06),.05*R*np.exp(-70*np.clip(u,0,1)),0)
        N=[392,494,587,494,440,523,659,523]
        for j,k in enumerate(np.arange(0,L,.25)):u=t-k;f0=N[j%8]*(1 if (j//8)%2==0 else .89);q=np.clip(u,0,1);a+=np.where((u>=0)&(u<.5),.17*(np.sin(2*np.pi*f0*q)+.45*np.sin(4*np.pi*f0*q)+.2*np.sin(6*np.pi*f0*q))*np.exp(-9*q),0)
        for k,v in H:u=t-k;q=np.clip(u,0,2);a+=np.where((u>=0)&(u<1.2),v*(.35*R*np.exp(-28*q)+.45*np.sin(2*np.pi*60*q)*np.exp(-6*q)+.13*np.sin(2*np.pi*1870*q)*np.exp(-7*q)+.09*np.sin(2*np.pi*2930*q)*np.exp(-9*q)),0)
        if S:a+=np.where((t>=S[0])&(t<S[1]),.10*np.sign(np.sin(2*np.pi*19*t))*np.sin(2*np.pi*140*t)*np.linspace(.6,1,len(t)),0)
        ST=g.evaluate('window.STOP||0')
        if ST:
            keep=np.where((t<ST)|(t>=H[-1][0]),1.,0.);a*=keep
            for k in np.arange(ST,L,.5):pass
            q=np.clip(t-H[-1][0],0,2);a=np.where(t>=H[-1][0],.75*(.35*R*np.exp(-28*q)+.5*np.sin(2*np.pi*(150-60*np.clip(q,0,.5))*q)*np.exp(-5*q)),a)
        w=wave.open(f'/tmp/{n}.wav','wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((np.tanh(a)*30000*.9).astype('<i2').tobytes());w.close()
        f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',f'/tmp/{n}.wav','-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-preset','veryfast','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',f'/tmp/{n}.tmp.mp4'],stdin=subprocess.PIPE)
        for i in range(round(L*30)):f.stdin.write(fr(i/30))
        f.stdin.close();assert f.wait()==0;subprocess.run(['mv',f'/tmp/{n}.tmp.mp4',sys.argv[3]],check=True)
    b.close()
