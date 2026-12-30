"""python3 check.py <slug>|all : transcribes each reel and builds a contact sheet. Read both before scheduling."""
import sys,glob,subprocess,os,re,sherpa_onnx,soundfile as sf,cv2,numpy as np
from episodes import EPS
from duels import DUELS
O=os.environ.get('MIM_OUT','/home/claude/mim');d=glob.glob(os.environ.get('MIM_VOICE','/home/claude/v/')+'asr/*')[0]
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=glob.glob(d+'/*encoder.int8.onnx')[0],decoder=glob.glob(d+'/*decoder.int8.onnx')[0],tokens=glob.glob(d+'/*tokens.txt')[0],num_threads=2)
rows=[]
for e in EPS+DUELS:
    if sys.argv[1:]!=['all'] and e['slug'] not in sys.argv[1:]:continue
    f=f"{O}/{e['slug']}.mp4";w='/tmp/c.wav';subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-ac','1','-ar','16000',w],check=True);y,s=sf.read(w,dtype='float32')
    st=r.create_stream();st.accept_waveform(s,y);r.decode_stream(st);print(f"\n{e['slug']} {len(y)/s:.1f}s\n SAID : {' '.join(x[0] for x in e['steps']) if 'steps' in e else ' '.join(x[1] for x in e.get('vo',[])) or '(no voice)'}\n HEARD: {st.result.text.strip()}")
    c=cv2.VideoCapture(f);n=int(c.get(7));im=[]
    for q in(0,.12,.3,.5,.7,.85,.98):c.set(1,int(n*q));im.append(cv2.resize(c.read()[1],(230,409),interpolation=cv2.INTER_AREA))
    rows.append(np.hstack(im))
for i in range(0,len(rows),5):cv2.imwrite(f'{O}/sheet{i//5}.jpg',np.vstack(rows[i:i+5]))
