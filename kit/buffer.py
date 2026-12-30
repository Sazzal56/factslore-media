"""Buffer access for Money in a Minute ONLY. The channel is fixed here on purpose: the same account holds other pages.
Key: file named by BUFFER_KEY_FILE (default /home/claude/.private/buffer.key, mode 600). Never commit, print or log the key.
  python3 buffer.py check                      is Buffer reachable, is the page connected
  python3 buffer.py queue                      everything scheduled, plus drafts and failed posts
  python3 buffer.py sent [days]                published posts with their numbers (default 14 days)
  python3 buffer.py schedule <slug> <when>     when = 2026-12-29T08:30 Melbourne time; add --go to really schedule it
  python3 buffer.py unschedule <post id> [...] take back posts that are still waiting (never a published one); add --go to really do it
Reading and scheduling use api.buffer.com. Video upload uses uploads.buffer.com. Both must be allowed in the network settings.
"""
import datetime as dt,json,os,sys,time,urllib.error,urllib.request
from zoneinfo import ZoneInfo
ORG='6b1780c014c6cdaf30f7e1d2';CH='6b1784815ead0a865d521c36';TZ=ZoneInfo('Australia/Melbourne')
RAW='https://raw.githubusercontent.com/Sazzal56/factslore-media/money-in-a-minute/videos/'
def q(query,v=None):
    k=open(os.environ.get('BUFFER_KEY_FILE','/home/claude/.private/buffer.key')).read().strip()
    r=urllib.request.Request('https://api.buffer.com',data=json.dumps({'query':query,'variables':v or {}}).encode(),headers={'Authorization':'Bearer '+k,'Content-Type':'application/json','User-Agent':'money-in-a-minute/1.0'})
    try:
        with urllib.request.urlopen(r,timeout=60) as f:d=json.load(f)
    except urllib.error.HTTPError as e:sys.exit(f'Buffer said {e.code}: '+e.read().decode()[:600].replace(k,'***'))
    if d.get('errors'):sys.exit('Buffer error: '+json.dumps(d['errors'])[:1200].replace(k,'***'))
    return d['data']
def upload(url,name):
    """Buffer fetches the public link and returns an asset id (docs: developers.buffer.com/guides/hosting-media.md). Unused assets are deleted after 7 days."""
    k=open(os.environ.get('BUFFER_KEY_FILE','/home/claude/.private/buffer.key')).read().strip()
    r=urllib.request.Request('https://uploads.buffer.com/uploads/url',data=json.dumps({'url':url,'metadata':{'filename':name,'organizationId':ORG}}).encode(),headers={'Authorization':'Bearer '+k,'Content-Type':'application/json','Prefer':'wait=55','User-Agent':'money-in-a-minute/1.0'})
    try:
        with urllib.request.urlopen(r,timeout=90) as f:a=json.load(f)
    except urllib.error.HTTPError as e:sys.exit(f'Upload refused {e.code} (403 = the key lacks assets:write): '+e.read().decode()[:600].replace(k,'***'))
    except urllib.error.URLError as e:sys.exit(f'uploads.buffer.com cannot be reached ({e.reason}). It must be allowed in the network settings; do not work around it.')
    w=5
    while a['status']=='processing' and w<=60:
        time.sleep(w);w*=2;a=q('query($i:AssetsInput!){assets(input:$i){edges{node{id status}}}}',{'i':{'organizationId':ORG,'ids':[a['id']]}})['assets']['edges'][0]['node']
    if a['status']!='ready':sys.exit(f'upload not ready: {a}')
    return a['id']
CREATE='mutation($i:CreatePostInput!){createPost(input:$i)%s{__typename ... on PostActionSuccess{post{id status dueAt}} ... on MutationError{message}}}'
def body(e,when,asset):return {'channelId':CH,'text':e['cap'],'mode':'customScheduled','schedulingType':'automatic','needsApproval':False,'dueAt':when.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S.000Z'),'assets':[{'video':{'id':asset,'metadata':{'title':' '.join(e['title'])}}}],'metadata':{'facebook':{'type':'reel'}}}
def channel():
    c=q('query($i:ChannelInput!){channel(input:$i){id name service isDisconnected isQueuePaused timezone}}',{'i':{'id':CH}})['channel']
    assert c['id']==CH and c['name']=='Money in a Minute',c
    return c
def posts(status,metrics=False,after=None,extra=None):
    f={'channelIds':[CH],'status':status};f.update(extra or {});out=[]
    m='metricsUpdatedAt metrics{name value unit}' if metrics else ''
    while True:
        p=q('query($i:PostsInput!,$a:String){posts(input:$i,first:50,after:$a){edges{node{id status text dueAt sentAt externalLink channelId error{message} assets{source thumbnail} '+m+'}} pageInfo{hasNextPage endCursor}}}',{'i':{'organizationId':ORG,'filter':f,'sort':[{'field':'dueAt','direction':'asc'}]},'a':after})['posts']
        out+=[e['node'] for e in p['edges']]
        if not p['pageInfo']['hasNextPage']:break
        after=p['pageInfo']['endCursor']
    assert all(x['channelId']==CH for x in out)
    return out
def local(s):return dt.datetime.fromisoformat(s.replace('Z','+00:00')).astimezone(TZ).strftime('%a %d %b %H:%M') if s else '-'
def episodes():
    from episodes import EPS
    from duels import DUELS
    return EPS+DUELS
NOTES=('General information, not financial advice. Voice and hand made with AI.','General information, not financial advice. Made with AI.')
def slug(x):
    s=' '.join(str(a.get('source') or '') for a in x['assets']);
    if '/videos/' in s:return s.split('/videos/')[1].split('.mp4')[0]
    n=lambda t:' '.join(t.split());return next((e['slug'] for e in episodes() if n(e['cap'])==n(x['text'])),'')
def main(a):
    if not a:return print(__doc__)
    if a[0]=='check':print(channel())
    elif a[0]=='queue':
        for x in posts(['scheduled','sending','draft','needs_approval','error']):print(f"{x['status']:<10}{local(x['dueAt'])}  {slug(x):<34}{x['id']}  {x['text'][:50]!r}"+(f"  ERROR {x['error']}" if x['error'] else ''))
    elif a[0]=='sent':
        since=dt.datetime.now(dt.timezone.utc)-dt.timedelta(days=int(a[1]) if len(a)>1 else 14)
        for x in posts(['sent'],True,extra={'dueAt':{'start':since.strftime('%Y-%m-%dT%H:%M:%SZ')}}):
            print(f"{local(x['sentAt'])}  {slug(x) or x['text'][:34]!r:<34} read {local(x['metricsUpdatedAt'])}  "+', '.join(f"{m['name']} {m['value']:g}" for m in x['metrics'])+f"  {x['externalLink']}")
    elif a[0]=='schedule':
        e=next(e for e in episodes() if e['slug']==a[1]);when=dt.datetime.fromisoformat(a[2]).replace(tzinfo=TZ);url=RAW+e['slug']+'.mp4'
        assert when>dt.datetime.now(TZ),'that time has passed'
        assert sum(e['cap'].count(n) for n in NOTES)==1,'caption needs the notice'
        assert not any(slug(x)==e['slug'] for x in posts(['scheduled','sending','sent'])),'already posted or queued'
        r=urllib.request.urlopen(urllib.request.Request(url,method='HEAD'),timeout=60);assert r.status==200 and int(r.headers['Content-Length'])>100000,'the video link does not answer'
        if '--go' not in a:return print('would schedule',e['slug'],when,url)
        channel();print(q(CREATE%'',{'i':body(e,when,upload(url,e['slug']+'.mp4'))})['createPost'])
    elif a[0]=='unschedule':
        waiting={x['id']:x for x in posts(['scheduled'])}  # this page only (posts() asserts the channel)
        ids=[i for i in a[1:] if i!='--go'];assert ids and all(i in waiting for i in ids),'every id must be a post still waiting on this page'
        for i in ids:
            assert dt.datetime.fromisoformat(waiting[i]['dueAt'].replace('Z','+00:00'))>dt.datetime.now(dt.timezone.utc)+dt.timedelta(minutes=5),'too close to its time'
            print('taking back' if '--go' in a else 'would take back',local(waiting[i]['dueAt']),slug(waiting[i]))
            if '--go' in a:print(q('mutation($i:DeletePostInput!){deletePost(input:$i){__typename ... on DeletePostSuccess{id} ... on MutationError{message}}}',{'i':{'id':i}})['deletePost'])
    else:print(__doc__)
if __name__=='__main__':main(sys.argv[1:])
