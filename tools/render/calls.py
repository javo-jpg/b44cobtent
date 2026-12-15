import json
B='https://raw.githubusercontent.com/javo-jpg/b44cobtent/main/'
m=json.load(open('manifest.json')); S=json.load(open('stories.json'))
U=lambda f: B+f.split('b44cobtent/')[1]
C=[]
for p in m:
    dt=f"{p['date']}T{p['time']}:00"
    pd={'dateTime':dt,'timezone':'America/Mexico_City'}
    media=[U(f) for f in p['files']]
    if p['kind']=='reel':
        info=dict(text=p['ig'],media=media,videoThumbnailUrl=U(p['cover']),providers=[{'network':'instagram'},{'network':'facebook'},{'network':'tiktok'}],publicationDate=pd,draft=p['draft'],autoPublish=True,
          instagramData={'type':'REEL','showReelOnFeed':True},facebookData={'type':'REEL'},tiktokData={'privacyOption':'PUBLIC_TO_EVERYONE','title':p['tt']})
    else:
        info=dict(text=p['ig'],media=media,providers=[{'network':'instagram'},{'network':'facebook'},{'network':'tiktok'}],publicationDate=pd,draft=p['draft'],autoPublish=True,
          instagramData={'type':'POST'},facebookData={'type':'POST'},tiktokData={'privacyOption':'PUBLIC_TO_EVERYONE','title':p['tt'],'autoAddMusic':True,'photoCoverIndex':0})
    C.append((p['id']+'-main',dt,info))
    if p['li']:
        t=p['time'] if p['kind']=='reel' else p['time']
        info=dict(text=p['li'],media=media if p['kind']!='reel' else media,providers=[{'network':'linkedin'}],publicationDate={'dateTime':f"{p['date']}T09:30:00" if False else dt,'timezone':'America/Mexico_City'},draft=p['draft'],autoPublish=True,linkedinData={'type':'post','previewIncluded':True})
        if p['kind']=='reel': info['videoThumbnailUrl']=U(p['cover'])
        C.append((p['id']+'-li',dt,info))
for day,t,path,lab in S:
    dt=f"2026-12-{day}T{t}:00"
    info=dict(media=[B+path],providers=[{'network':'instagram'},{'network':'facebook'}],publicationDate={'dateTime':dt,'timezone':'America/Mexico_City'},draft=False,autoPublish=True,instagramData={'type':'STORY'},facebookData={'type':'STORY'})
    C.append(('ST'+day,dt,info))
json.dump(C,open('calls.json','w'),ensure_ascii=False)
print(len(C))
for i,(k,dt,info) in enumerate(C[:3]): print(i,k,dt,json.dumps(info,ensure_ascii=False))
