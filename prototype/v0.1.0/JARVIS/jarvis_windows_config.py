import json
import tomlkit

def enable_windows_tools(home):
    config=home/'config.toml'; policy=home/'capabilities.json'
    cfg=tomlkit.parse(config.read_text(encoding='utf-8')); pol=json.loads(policy.read_text(encoding='utf-8'))
    if not cfg['security']['enabled'] or not cfg['security']['capabilities']['enabled'] or not cfg['security']['capabilities']['default_deny']:
        raise RuntimeError('Windows tools require active default-deny security')
    agents=[a for a in pol['agents'] if a['agent_id']=='_default']
    if len(agents)!=1: raise RuntimeError('Expected one default capability policy')
    names={'jarvis_windows_hardware','jarvis_windows_open_app'}
    tools=set(str(cfg['tools']['enabled']).split(',')); tools.update(names)
    for name in sorted(names):
        grant={'capability':'system:admin','pattern':name}
        if grant not in agents[0]['grants']: agents[0]['grants'].append(grant)
    cfg['tools']['enabled']=','.join(sorted(tools))
    policy.write_text(json.dumps(pol,indent=2),encoding='utf-8')
    config.write_text(tomlkit.dumps(cfg),encoding='utf-8')
