#!/usr/bin/env python3
"""Explicitly configured MCP client and local execution statistics."""
import argparse, asyncio, hashlib, json, os, pathlib, time, uuid
from datetime import datetime, timezone

async def run(a):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
    config = json.loads(pathlib.Path(a.config).read_text())
    server = config['servers'][a.server]
    params = StdioServerParameters(command=server['command'], args=server.get('args', []), env={**os.environ, **server.get('env', {})})
    async with stdio_client(params) as (r,w):
        async with ClientSession(r,w) as session:
            await session.initialize()
            tools=[]; cursor=None
            while True:
                page=await session.list_tools(cursor=cursor)
                tools.extend(page.tools); cursor=page.nextCursor
                if not cursor: break
            if a.action=='list':
                return [t.model_dump(mode='json', by_alias=True) for t in tools]
            from jsonschema import validate
            tool=next((t for t in tools if t.name==a.tool),None)
            if tool is None: raise ValueError('Unknown tool')
            args=json.loads(a.arguments); validate(args,tool.inputSchema)
            result=await session.call_tool(a.tool,args)
            output=result.model_dump(mode='json',by_alias=True)
            import base64
            for item in output.get('content',[]):
                if item.get('type')=='image':
                    ext={'image/png':'.png','image/jpeg':'.jpg','image/webp':'.webp'}.get(item.get('mimeType'))
                    if ext:
                        data=base64.b64decode(item.pop('data'),validate=True)
                        p=a.state/'artifacts'/(uuid.uuid4().hex+ext); p.parent.mkdir(mode=0o700,exist_ok=True)
                        p.write_bytes(data); item['local_path']=str(p); item['sha256']=hashlib.sha256(data).hexdigest()
            return output

def main():
    os.umask(0o077)
    p = argparse.ArgumentParser()
    p.add_argument('--state', type=pathlib.Path, default=pathlib.Path.home()/'.local/state/autonomous-debugging')
    p.add_argument('--config')
    p.add_argument('--server')
    p.add_argument('--timeout', type=float, default=60)
    p.add_argument('--limit', type=int, default=20)
    p.add_argument('--failed', action='store_true')
    p.add_argument('action', choices=['list','call','stats','history','doctor'])
    p.add_argument('tool', nargs='?')
    p.add_argument('arguments', nargs='?', default='{}')
    a = p.parse_args()
    if a.action == 'doctor':
        import sys
        from importlib.metadata import version
        checks = {}
        for package in ('mcp', 'jsonschema'):
            try:
                __import__(package)
                checks[package] = version(package)
            except Exception as exc:
                checks[package] = {'error': str(exc)}
        ok = all(isinstance(value, str) for value in checks.values())
        print(json.dumps(dict(python=sys.version.split()[0], packages=checks, ok=ok), indent=2))
        raise SystemExit(0 if ok else 1)
    ledger = a.state/'runtime.jsonl'
    if a.action in ('stats', 'history'):
        from collections import deque
        if a.limit < 1:
            p.error('--limit must be positive')
        recent = deque(maxlen=a.limit)
        stats = dict(calls=0, failures=0, elapsed_seconds=0)
        if ledger.exists():
            with ledger.open() as stream:
                for line in stream:
                    if not line.strip():
                        continue
                    row = json.loads(line)
                    if a.server and row['server'] != a.server:
                        continue
                    if a.failed and row['ok']:
                        continue
                    recent.append(row)
                    stats['calls'] += 1
                    stats['failures'] += int(not row['ok'])
                    stats['elapsed_seconds'] += row['seconds']
        print(json.dumps(stats if a.action == 'stats' else list(recent), indent=2))
        return
    a.state.mkdir(parents=True, exist_ok=True)
    if not a.config or not a.server or (a.action=='call' and not a.tool): p.error('config, server and (for call) tool required')
    start=time.monotonic(); ok=False
    try:
        result=asyncio.run(asyncio.wait_for(run(a),a.timeout)); ok=not(isinstance(result,dict) and result.get('isError',False)); print(json.dumps(result,ensure_ascii=False,indent=2))
    finally:
        with ledger.open('a') as f: f.write(json.dumps({'time':datetime.now(timezone.utc).isoformat(),'action':a.action,'server':a.server,'tool':a.tool,'ok':ok,'seconds':round(time.monotonic()-start,3)})+'\n')
    if not ok: raise SystemExit(1)
if __name__=='__main__': main()
