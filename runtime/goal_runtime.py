#!/usr/bin/env python3
"""Local single-writer goal tracker. Evidence is supplied by the agent."""
import argparse, json, pathlib, tempfile, os
from datetime import datetime, timezone
p=argparse.ArgumentParser(); p.add_argument('--state',required=True,type=pathlib.Path); p.add_argument('action',choices=['init','add','set','next','status','accept','complete']); p.add_argument('--id'); p.add_argument('--text'); p.add_argument('--criterion'); p.add_argument('--depends',nargs='*',default=[]); p.add_argument('--state-value',choices=['pending','running','done','blocked','failed']); p.add_argument('--evidence'); a=p.parse_args()
def require(ok,msg):
    if not ok: p.error(msg)
if a.action=='init':
    require(not a.state.exists(),'state already exists'); require(a.text and a.criterion,'goal and acceptance criterion required'); s={'goal':a.text,'criterion':a.criterion,'acceptance':None,'tasks':{},'history':[],'complete':False}
else:
    s=json.loads(a.state.read_text())
t=s['tasks']; ready=lambda x: all(t[d]['status']=='done' for d in x['depends'])
if a.action=='add':
    require(a.id and a.id not in t and a.text and a.criterion,'unique ID, text and criterion required'); require(all(d in t for d in a.depends),'dependencies must already exist'); t[a.id]={'text':a.text,'criterion':a.criterion,'depends':a.depends,'status':'pending','evidence':None}
elif a.action=='set':
    require(a.id in t and a.state_value,'task and status required'); x=t[a.id]; require(a.state_value not in ('running','done') or ready(x),'dependencies incomplete'); require(a.state_value!='done' or a.evidence,'completion requires evidence'); x.update(status=a.state_value,evidence=a.evidence)
    if a.state_value!='done':
        changed={a.id}
        for k,v in t.items():
            if k!=a.id and changed.intersection(v['depends']):
                v.update(status='pending',evidence=None); changed.add(k)
elif a.action=='accept':
    require(t and all(x['status']=='done' for x in t.values()) and a.evidence,'all tasks and acceptance evidence required'); s['acceptance']=a.evidence
elif a.action=='complete':
    require(t and all(x['status']=='done' for x in t.values()) and s['acceptance'],'tasks and acceptance must be verified'); s['complete']=True
elif a.action=='next':
    print(json.dumps([k for k,x in t.items() if x['status']=='pending' and ready(x)])); raise SystemExit
elif a.action=='status':
    print(json.dumps(s,indent=2)); raise SystemExit
if a.action in ('add','set'): s.update(complete=False,acceptance=None)
s['history'].append({'time':datetime.now(timezone.utc).isoformat(),'action':a.action,'id':a.id,'status':a.state_value,'evidence':a.evidence})
a.state.parent.mkdir(parents=True,exist_ok=True)
with tempfile.NamedTemporaryFile(mode='w',dir=a.state.parent,delete=False) as f:
    json.dump(s,f,indent=2); name=f.name
os.replace(name,a.state); print(json.dumps({'complete':s['complete'],'tasks':len(t)}))
