"""Integrate native controls in the original bundled HR-Presents signature app.

The stored HTML remains untouched. Anchors are specific to the original
Full Native release; a missing/ambiguous anchor is a hard startup error.
"""
def render_signature(html):
    def replace(old,new):
        nonlocal html
        if html.count(old)!=1:
            raise RuntimeError("Unsupported signature UI revision: "+old[:100])
        html=html.replace(old,new,1)
    replace("<head>",'<head><script src="/unified-ui/jarvis-native.js"></script><style>.jarvis-native-panel{display:grid;gap:12px;min-width:0}.jarvis-native-panel select,.jarvis-native-panel textarea{width:100%;background:#141820;color:#e1e7ed;border:1px solid #374151;border-radius:8px;padding:10px}.jarvis-native-panel pre{max-height:260px;overflow:auto;white-space:pre-wrap;overflow-wrap:anywhere}.jarvis-native-panel .native-row{display:flex;gap:8px;flex-wrap:wrap}.jarvis-native-panel small{display:block}.jarvis-native-panel label{display:grid;gap:6px}.jarvis-native-panel button{white-space:normal}</style>')
    replace("function QP(){","const JARVISRail=window.JarvisNative.makeRail(j);const JARVISPanel=window.JarvisNative.makePanel(j);const JARVISMarkdown=window.JarvisNative.makeMarkdown(j);const JARVISPlayback=window.JarvisNative.makePlayback(j);const JARVISProof=window.JarvisNative.makeProof(j);const JARVISModes=window.JarvisNative.makeChatModes(j);function QP(){")
    replace("await sn.listen():await sn.send(hn,ae)","await sn.listen(ft):await sn.send(hn,ae,ft)")
    replace('bt.current&&tn.state==="Speaking"&&tn.live_response?.answer','bt.current&&tn.live_response?.answer')
    replace('["General","Intelligence","API keys","Voice","Appearance","Data controls","Privacy","About"]','["General","Intelligence","API keys","Voice","Tools & MCP","Appearance","Data controls","Privacy","About"]')
    # Replace the legacy provider controls with native controls INSIDE the
    # existing settings body. No second shell, page, or React root.
    start=html.index('const Ee=Vt||gt||!qt||mt||!vt,ho=')
    end=html.index(',Ai=gt&&L===',start)
    html=html[:start]+'const Ee=Vt||gt||!qt||mt||!vt,ho=F.jsx(JARVISPanel,{category:c,disabled:Ee,onRefresh:xt},c)'+html[end:]
    replace('(c==="Intelligence"||c==="API keys")&&ho','(["Intelligence","API keys","Agents","Tools & MCP","Research","Memory","Workspace","Engineering","Telemetry"].includes(c))&&ho')
    replace('Tt?.cloud_enabled?"Automatic":"Local only"','Tt?.model==="jarvis-local"?(Tt.cloud_enabled?"Hybrid":"Local Qwen"):Tt?.model||"Connecting"')
    start=html.index('s==="model"&&F.jsx("div",{className:"dropdown model-menu"')
    end=html.index(']}),F.jsx("small",{className:"engine-status"',start)
    html=html[:start]+'s==="model"&&F.jsx("div",{className:"dropdown model-menu",children:F.jsx("button",{onClick:()=>{t("");d("Intelligence");D("Settings")},children:"Intelligence settings"})})'+html[end:]
    replace('placeholder:Tt?.cloud_enabled?"Current message only…":G?"Ask a follow-up…":"Ask anything…"','placeholder:G?"Ask a follow-up…":"Ask anything…"')
    replace('Tt?.cloud_enabled&&F.jsx("button",{title:"Standalone question without agent tools",disabled:Ee||!K.trim(),onClick:()=>D("Ask cloud once"),children:"Ask only"})','null')
    start=html.index('F.jsxs("button",{className:"rail-action",title:"Projects"')
    end=html.index('F.jsx("small",{children:"Your chats"})',start)
    html=html[:start]+'F.jsx(JARVISRail,{onOpen:at=>{t("");at==="Assistant"?D(""):at==="Settings"?(d("General"),D("Settings")):(d(at),D("Operations"))}}),'+html[end:]
    replace('className:z==="Settings"?"modal settings-shell":"modal"','className:z==="Settings"?"modal settings-shell":z==="Operations"?"modal jarvis-operations":"modal"')
    replace('F.jsx(N_,{children:z})','F.jsx(N_,{children:z==="Operations"?c:z})')
    replace('z==="Settings"&&F.jsxs("div",{className:"settings-layout"','z==="Operations"&&F.jsx("div",{className:"settings-body",children:F.jsx(JARVISPanel,{category:c,disabled:Ee,onRefresh:xt},c)}),z==="Settings"&&F.jsxs("div",{className:"settings-layout"')
    replace('c==="Voice"&&F.jsxs(F.Fragment,{children:[','c==="Voice"&&F.jsxs(F.Fragment,{children:[F.jsx(JARVISPanel,{category:"Voice",disabled:Ee,onRefresh:xt}),')
    replace('checked:v?.preview??!1','checked:window.JarvisNative.voicePreview()')
    replace('Voice preference is controlled by the engine.','Voice preference is controlled locally.') if 'Voice preference is controlled by the engine.' in html else None
    replace('at&&typeof at.cloud_enabled=="boolean"?Gt(at):Gt(void 0)','at&&typeof at.cloud_enabled=="boolean"?(Gt(at),typeof at.voice==="boolean"&&pt(at.voice)):Gt(void 0)')
    start=html.index("function ZP({text:s})")
    end=html.index("function KP(",start)
    html=html[:start]+'function ZP({text:s}){return F.jsx(JARVISMarkdown,{text:s})}'+html[end:]
    replace('F.jsx(WP,{result:at.result,run:xe=>Ue(!1,!1,xe),disabled:Ee})','F.jsx(JARVISProof,{result:at.result}),F.jsx(JARVISPlayback,{text:at.answer}),F.jsx(WP,{result:at.result,run:xe=>Ue(!1,!1,xe),disabled:Ee})')
    replace('He.voice_error&&ht("Speech output unavailable. The text response is shown.")','He.voice_error&&ht("Speech: "+He.voice_error+". Use Read aloud to retry.")')
    replace('</head>','<style>.jarvis-markdown p{white-space:pre-wrap;margin:.5em 0}.jarvis-markdown h2,.jarvis-markdown h3,.jarvis-markdown h4{margin:.8em 0 .4em}.jarvis-markdown ul,.jarvis-markdown ol{padding-left:1.5em}.jarvis-markdown a{color:#85caff;overflow-wrap:anywhere}.jarvis-table-scroll{overflow-x:auto}.jarvis-markdown table{border-collapse:collapse;max-width:100%}.jarvis-markdown td,.jarvis-markdown th{border:1px solid #374151;padding:6px 9px;text-align:left}.jarvis-proof{display:grid;gap:4px;margin:8px 0;color:#9aa8b6}.jarvis-playback{display:flex;gap:8px;flex-wrap:wrap;align-items:center}.jarvis-playback audio{max-width:100%;height:36px}.jarvis-native-panel input[type=checkbox]{width:auto}.jarvis-op-nav{display:grid;gap:2px;min-height:0;flex-shrink:0;max-height:50vh;overflow-y:auto;scrollbar-width:thin}.jarvis-op-nav>.rail-action{display:flex;align-items:center;gap:10px;text-align:left;min-height:32px;padding:5px 8px;width:100%;color:inherit;white-space:nowrap}.jarvis-op-nav>.rail-action svg{flex:none}.jarvis-op-nav>.rail-action:hover,.jarvis-op-nav>.rail-action:focus-visible{background:#292929;border-radius:8px}.rail-compact .jarvis-op-nav .rail-label{display:none}.rail-compact .jarvis-op-nav>.rail-action{justify-content:center;padding:5px 0}.jarvis-operations{width:min(760px,94vw);max-height:90vh;overflow:auto}.jarvis-operations .jarvis-native-panel{margin-top:16px}.jarvis-native-panel button[aria-pressed=true]{outline:1px solid #8793a0}@media(max-height:720px){.jarvis-op-nav{gap:0}.jarvis-op-nav>.rail-action{min-height:26px;padding-block:2px}.jarvis-op-nav svg{width:17px;height:17px}}</style></head>')
    replace("JSON.stringify(at.result,null,2)",'window.JarvisNative.formatFields(at.result).join("\\n")')
    replace('F.jsx("span",{className:"grow"}),gt?F.jsxs("button",{className:"global-stop"','F.jsx(JARVISModes,{disabled:Ee}),F.jsx("span",{className:"grow"}),gt?F.jsxs("button",{className:"global-stop"')
    # Inline workspace: leave the assistant section mounted (including the orbital
    # canvas), and put the operational pages in the same workspace, not a portal.
    replace("const JARVISRail=window.JarvisNative.makeRail(j);","const JARVISDecision=window.JarvisNative.makeDecision(j);const JARVISActivity=window.JarvisNative.makeActivity(j);const JARVISDock=window.JarvisNative.makeDock(j);const JARVISRail=window.JarvisNative.makeRail(j);")
    replace('tn.review&&D(""),','')
    replace('F.jsx(JARVISRail,{onOpen:at=>{t("");','F.jsx(JARVISRail,{active:Ot?"Search chats":z==="Operations"?c:z||"Assistant",onOpen:at=>{Yt(!1);t("");')
    replace('F.jsxs("section",{children:[F.jsxs("div",{className:"stage"','F.jsx(JARVISDecision,{}),O&&F.jsx(KP,{ticket:O},O.id),F.jsx(JARVISActivity,{onEngineering:()=>{Yt(!1);d("Workspace");D("Operations")}}),gt&&(!!z||Ot)&&F.jsxs("div",{className:"jarvis-activity",children:[F.jsxs("div",{children:[F.jsx("strong",{children:L}),F.jsx("small",{children:G?.answer||G?.prompt||"Native request in progress"})]}),F.jsx("button",{onClick:x,disabled:T,children:T?"Stopping…":"Stop current task"})]}),F.jsxs("section",{className:"jarvis-assistant",hidden:!!z||Ot,children:[F.jsxs("div",{className:"stage"')
    # Native permission content, original decision endpoint and full payload.
    i=html.index("function KP({ticket:s})")
    k=html.index("const JARVISDecision=",i)
    html=html[:i]+'function KP({ticket:s}){const[t,n]=j.useState(false),[a,o]=j.useState("");async function u(p){if(t)return;n(true);try{if(!(await Ii()?.settings_action("review_decision",s.id,p))?.success)throw Error("Approval expired or request failed");}catch(e){o(e.message);n(false)}}return F.jsxs("div",{className:"jarvis-inline-decision","aria-label":"Native permission required",role:"region",children:[F.jsx("h3",{children:"Native permission required"}),F.jsx("p",{children:s.description}),F.jsx("pre",{children:window.JarvisNative.formatFields(s.payload??{}).join("\\n")}),F.jsxs("div",{className:"native-row",children:[F.jsx("button",{disabled:t,onClick:()=>u(false),children:"Decline"}),F.jsx("button",{disabled:t,className:"confirm",onClick:()=>u(true),children:"Approve action"})]}),a&&F.jsx("p",{role:"status",children:a})]})}' +html[k:]
    # Extract original settings/profile/history/privacy/search content, retaining
    # the existing controls and React state but not the Radix dialog wrappers.
    i=html.index('F.jsx(A_,{open:!!z,onOpenChange:')
    k=html.index('F.jsx(A_,{open:Ot,onOpenChange:Yt',i)
    l=html.index(',O&&F.jsx(KP,{ticket:O},O.id)]})}rR.createRoot',k)
    old=html[i:k-1]
    search=html[k:l]
    content=old[old.index('z==="Profile"&&'):]
    assert content.endswith(']})]})})')
    content=content[:-len(']})]})})')]
    # Dock remains mounted across navigation. Original settings content is reused.
    content=content.replace('z==="Operations"&&F.jsx("div",{className:"settings-body",children:F.jsx(JARVISPanel,{category:c,disabled:Ee,onRefresh:xt},c)}),','')
    search_content=search[search.index('F.jsx("input",{autoFocus:'): ]
    assert search_content.endswith(']})]})})')
    search_content=search_content[:-len(']})]})})')]
    inline='F.jsxs("div",{className:"jarvis-page",hidden:!z&&!Ot,children:[F.jsxs("div",{className:"jarvis-page-head",children:[F.jsx("h1",{children:Ot?"Search chats":z==="Operations"?(c==="Engineering"?"Coding":c):z})]}),F.jsx(JARVISDock,{category:c,visible:z==="Operations"&&!Ot,disabled:Ee,onRefresh:xt,onChat:xe=>Ue(!1,!1,xe),onStop:x,turns:ft,live:G,running:gt}),Ot?F.jsxs("div",{className:"jarvis-native-panel",children:['+search_content+']}):z!=="Operations"&&F.jsxs("div",{className:"jarvis-native-panel",children:['+content+']})]})'
    # Replace only the settings fragment, keeping all native React state and callbacks.
    old_nav='"General","Intelligence","API keys","Voice","Tools & MCP","Appearance","Data controls","Privacy","About"'
    if inline.count(old_nav)!=1: raise RuntimeError("Settings categories anchor unavailable")
    inline=inline.replace(old_nav,'"General","Intelligence","Voice","Permissions"',1)
    begin=inline.index('F.jsxs("div",{className:"settings-body",children:[F.jsx("h3",{children:c})')
    finish=inline.index('c==="About"&&',begin)
    about_end=inline.index(']})]})]})]})',finish)
    # The first closing ]}) ends the About fragment; keep the surrounding shell.
    about_end+=len(']})')
    body = '''F.jsx("h3",{children:c}),
    c==="Intelligence"&&F.jsx(JARVISPanel,{category:"Intelligence",disabled:Ee,onRefresh:xt}),
    c==="Voice"&&F.jsxs(F.Fragment,{children:[
      F.jsxs("label",{children:[F.jsx("input",{type:"checkbox",checked:St,disabled:Ee,onChange:()=>pe("voice")})," Read responses aloud"]}),
      F.jsxs("label",{children:[F.jsx("input",{type:"checkbox",disabled:Ee,checked:window.JarvisNative.voicePreview(),onChange:at=>pe("voice_preview","",at.target.checked)})," Review transcript before sending"]}),
      F.jsx("p",{children:"Voice preferences apply to this browser session. Microphone and speaker access use browser/system settings."}),
      F.jsx(JARVISPanel,{category:"Voice",disabled:Ee,onRefresh:xt})]}),
    c==="Permissions"&&F.jsxs(F.Fragment,{children:[
      F.jsx("p",{children:"Native permissions remain in force. Workspace access and browser tools depend on native grants; Windows desktop automation is not included. Change tool grants or MCP registration with Native-CLI.cmd, not with this interface."}),
      F.jsx("p",{children:"Cloud requests can disclose prompt and workspace data if you explicitly enable cloud routing. Clearing conversation history does not erase persistent backend memory or files."}),
      F.jsx(JARVISPanel,{category:"Approvals",disabled:false,onRefresh:xt}),
      F.jsxs("details",{children:[F.jsx("summary",{children:"Tool credentials"}),F.jsx(JARVISPanel,{category:"Tools & MCP",disabled:Ee,onRefresh:xt})]})]}),
    c==="General"&&F.jsxs(F.Fragment,{children:[
      F.jsxs("label",{children:["Display name",F.jsx("input",{value:b,disabled:!Wt,maxLength:48,onChange:at=>C(at.target.value)})]}),
      F.jsxs("label",{children:[F.jsx("input",{type:"checkbox",disabled:!Wt,checked:I,onChange:at=>A(at.target.checked)})," Pause orbital animation"]}),
      F.jsxs("label",{children:[F.jsx("input",{type:"checkbox",disabled:!Wt,checked:w,onChange:at=>V(at.target.checked)})," Reduce graphics load"]}),
      F.jsx("h4",{children:"Conversation history"}),
      F.jsx("p",{children:"Saved chats are local. Clear only your saved conversations, not backend memory, files or task records."}),
      F.jsx("button",{disabled:Ee,onClick:At,children:"Clear all conversations"}),
      F.jsx("p",{children:"Manage saved memory from the Memory sidebar."})]}),
    Nt&&F.jsx("p",{role:"status",children:Nt})'''
    prefix='F.jsxs("div",{className:"settings-body jarvis-settings-card",children:['
    inline=inline[:begin]+prefix+body+inline[about_end:]
    # Insert before original footer inside workspace; remove external dialogs.
    html=html[:i]+html[l:]
    replace(',O&&F.jsx(KP,{ticket:O},O.id)]})}rR.createRoot',']})}rR.createRoot')
    replace('F.jsxs("footer",{className:"flex justify-between items-center"',''+inline+',F.jsxs("footer",{className:"flex justify-between items-center"')
    replace('onClick:()=>D("Privacy")','onClick:()=>{d("Permissions");D("Settings")}')
    # Keep direct operational navigation; profile's old API-key shortcut is merged into Intelligence.
    replace('[["Profile",h2],["Settings",f2],["API keys",s2],["History",eE]]','[["Settings",f2]]')
    replace('at==="API keys"?(d("API keys"),D("Settings")):(d("General"),D(String(at)))','(d("Intelligence"),D("Settings"))')
    replace('at==="Settings"?(d("General"),D("Settings"))','at==="Settings"?(d("General"),D("Settings"))')
    # Keep live voice task status visible rather than only the spinner.
    replace('F.jsx("div",{className:"task-progress","aria-hidden":"true",children:F.jsx("span",{})})','F.jsx("div",{className:"task-progress","aria-hidden":"true",children:F.jsx("span",{})}),G?.answer&&F.jsx("p",{role:"status",children:G.answer})')
    # Existing history mutations also use the same explicit inline decision.
    replace('function q(at){const ae=window.prompt("Rename chat",at.title)?.trim();','async function q(at){const ae=await window.JarvisNative.askInline("Rename chat","Change the saved conversation title.",{textValue:at.title,approveLabel:"Save name"});')
    replace('function Ft(at){bt.current||Qt.current||!window.confirm("Delete this conversation?")||','async function Ft(at){bt.current||Qt.current||!await window.JarvisNative.askInline("Delete conversation",at.title,{approveLabel:"Delete"})||bt.current||Qt.current||')
    replace('function At(){bt.current||Qt.current||!window.confirm("Delete all saved conversations? Backend memory is separate.")||','async function At(){bt.current||Qt.current||!await window.JarvisNative.askInline("Clear conversation history","Delete all saved conversations? Backend memory is separate.",{approveLabel:"Delete all conversations"})||bt.current||Qt.current||')
    replace('Long approvals open in a scrollable review. Short confirmations may use desktop dialogs.','Approvals are reviewed inline; no operation is authorized by navigation alone.')
    replace('</head>',"""<style>
    .jarvis-assistant[hidden],.jarvis-page[hidden],.jarvis-dock[hidden],.jarvis-dock [hidden]{display:none!important}
    .jarvis-page{flex:1;min-height:0;overflow:auto;width:min(1000px,100% - 36px);margin:0 auto;padding:12px 0 24px;text-align:left;display:flex;flex-direction:column;gap:18px}
    .jarvis-page-head{display:flex;align-items:center;justify-content:space-between;gap:12px;border-bottom:1px solid #303030;padding-bottom:12px}
    .jarvis-page-head h1{font-size:24px;font-weight:600;letter-spacing:-.025em}
    .jarvis-page .settings-layout{width:100%;min-height:0;grid-template-columns:minmax(120px,190px) minmax(0,1fr)}
    .jarvis-page .settings-body{max-height:none;overflow:visible}
    .jarvis-page input:not([type=checkbox]),.jarvis-inline-decision input{background:#171717;border:1px solid #383838;border-radius:9px;padding:10px;min-width:0;width:100%}
    .jarvis-page .jarvis-native-panel button,.jarvis-inline-decision button{border:1px solid #383838;background:#171717}
    .jarvis-page .jarvis-native-panel button:hover,.jarvis-inline-decision button:hover{background:#292929}
    .jarvis-page .jarvis-native-panel button[aria-pressed=true],.jarvis-op-nav button[aria-current=page]{background:#252d37;color:#d8eaff}
    .jarvis-inline-decision{flex:none;display:grid;gap:8px;margin:6px auto;width:min(900px,100% - 36px);padding:14px;border:1px solid #566984;border-radius:14px;background:#12161d;color:#ececec;max-height:35vh;overflow:auto;text-align:left}
    .jarvis-inline-decision h3{font-weight:600;color:#c5ddff}.jarvis-inline-decision pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:22vh;overflow:auto;font:inherit;font-size:13px}
    .jarvis-inline-decision .native-row{display:flex;gap:8px;justify-content:flex-end;flex-wrap:wrap}.jarvis-inline-decision button.confirm{background:#d4e6ff;color:#12161d}
    .jarvis-activity{display:flex;align-items:center;gap:8px;flex:none;margin:4px auto;width:min(900px,100% - 36px);padding:8px 12px;border:1px solid #303030;border-radius:10px;background:#111}.jarvis-activity>div{flex:1;min-width:0}.jarvis-activity small{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#a3a3a3}.jarvis-activity button{font-size:12px;padding:6px 9px;flex:none}.jarvis-page .native-row{align-items:center}.jarvis-page input[type=checkbox]{width:auto}
    @media(max-width:650px){.jarvis-page .settings-layout{display:flex;flex-direction:column}.jarvis-page .settings-layout nav{display:flex;flex-wrap:wrap}.jarvis-page-head h1{font-size:19px}.jarvis-inline-decision{max-height:40vh}}
    </style></head>""")
    replace('</head>',"""<style>
    /* HR-Presents: restrained graphite and arctic-blue polish; orbital canvas untouched. */
    .jarvis-v7 .sidebar.rail-expanded{background:#0c1016;width:244px;padding:16px 12px;gap:4px;border-right:1px solid #202835}
    .jarvis-v7 .sidebar.rail-compact{background:#0c1016;border-right:1px solid #202835}
    .jarvis-v7 .sidebar .sidehead strong{letter-spacing:.19em;color:#e8f1fb;font-size:14px}
    .jarvis-v7 .sidebar .jarvis-op-nav{margin:8px 0 12px;padding:8px 0;border-top:1px solid #222a35;border-bottom:1px solid #222a35;gap:3px;max-height:none;overflow:visible}
    .jarvis-v7 .sidebar .jarvis-op-nav>.rail-action{justify-content:flex-start;text-align:left;min-height:37px;padding:8px 11px;border-radius:8px;border:1px solid transparent;color:#b4c0ce;font-size:13px;font-weight:500;gap:11px;outline:none}
    .jarvis-v7 .sidebar .jarvis-op-nav>.rail-action svg{width:18px;height:18px;color:#8c9db1}
    .jarvis-v7 .sidebar .jarvis-op-nav>.rail-action[aria-current=page]{background:#1c2b41;border-color:#314562;color:#e4efff;box-shadow:inset 2px 0 #83baff}
    .jarvis-v7 .sidebar .jarvis-op-nav>.rail-action[aria-current=page] svg{color:#a4caff}
    .jarvis-v7 .sidebar .jarvis-op-nav>.rail-action:focus-visible{outline:2px solid #86baff;outline-offset:-2px}
    .jarvis-v7 .sidebar.rail-compact .jarvis-op-nav>.rail-action{justify-content:center;padding:8px 0}
    .jarvis-v7 .sidebar>small{color:#8492a4;font-size:11px;letter-spacing:.045em;margin:8px 10px 4px}
    .jarvis-v7 .sidebar .sidehistory{min-height:0;overflow:auto;scrollbar-width:thin}
    .jarvis-v7 .sidebar .sidehistory button{font-size:13px;color:#b7c2cf}
    .jarvis-v7 .sidebar .sideprofile{border-top:1px solid #222a35;border-radius:0;padding-top:12px}
    .jarvis-v7 .engine-status{display:inline-flex;align-items:center;gap:6px;color:#9fadc0;font-size:12px}
    .jarvis-page{width:min(1000px,100% - 48px);padding:28px 0 32px;gap:22px;color:#dce5f1}
    .jarvis-page-head{border-bottom:1px solid #26303e;padding-bottom:18px}
    .jarvis-page-head h1{font-size:27px;font-weight:600;letter-spacing:-.035em;color:#f1f5fc;margin:0}
    .jarvis-page-head button{border:1px solid #303e50;background:#131b25;color:#bcd3ef;border-radius:8px;font-size:12px;padding:8px 12px}
    .jarvis-page .settings-layout{margin-top:0;grid-template-columns:minmax(150px,190px) minmax(0,1fr);gap:24px;align-items:start}
    .jarvis-page .settings-layout nav{gap:3px;border-right:1px solid #202a37;padding:0 12px 0 0}
    .jarvis-page .settings-layout nav button{background:transparent;border:1px solid transparent;outline:none;box-shadow:none;text-align:left;justify-content:flex-start;min-height:37px;padding:8px 11px;font-size:13px;color:#9eacbd;border-radius:8px}
    .jarvis-page .settings-layout nav button:hover{background:#151d29;color:#e4efff}
    .jarvis-page .settings-layout nav button[aria-pressed=true]{background:#1b293d;border-color:#30425b;color:#dceaff;box-shadow:inset 2px 0 #83baff}
    .jarvis-page .settings-layout nav button:focus-visible{outline:2px solid #86baff;outline-offset:-2px}
    .jarvis-page .jarvis-settings-card,.jarvis-page .jarvis-dock>.jarvis-native-panel,.jarvis-page .jarvis-dock>div:not([hidden])>.jarvis-native-panel{background:#10151d;border:1px solid #242e3d;border-radius:14px;padding:24px;min-width:0}
    .jarvis-page .settings-body h3,.jarvis-page .settings-body h4,.jarvis-page .jarvis-native-panel h3{font-size:17px;color:#ecf3ff;font-weight:600;margin:0 0 10px}
    .jarvis-page .settings-body label,.jarvis-page .jarvis-native-panel label{font-size:13px;color:#b0bed0;gap:7px}
    .jarvis-page input:not([type=checkbox]),.jarvis-page textarea,.jarvis-page select{background:#0b1017;border:1px solid #303c4e;border-radius:8px;color:#e5edf7;padding:10px 12px;font-size:14px}
    .jarvis-page input:focus-visible,.jarvis-page textarea:focus-visible,.jarvis-page select:focus-visible{outline:2px solid #79aaff;outline-offset:1px}
    .jarvis-page .settings-body input:not([type=checkbox]):not([type=range]){max-width:480px}
    .jarvis-page .jarvis-native-panel p,.jarvis-page .jarvis-native-panel small{color:#a9b8ca;font-size:13px;line-height:1.6}
    .jarvis-page .jarvis-native-panel button{background:#1b2533;border:1px solid #34445a;color:#dce9fa;padding:8px 12px;border-radius:8px;font-size:13px;min-height:34px;outline:none}
    .jarvis-page .jarvis-native-panel button:focus-visible{outline:2px solid #86baff}
    .jarvis-page .jarvis-native-panel button:disabled{opacity:.42;cursor:not-allowed}
    .jarvis-page .jarvis-native-panel pre{background:#0b1017;border:1px solid #263141;border-radius:8px;padding:12px;color:#b9cbe1;font-size:12px}
    .jarvis-page .jarvis-file-row{justify-content:space-between;align-items:center;padding:9px 10px;background:#0b1017;border:1px solid #263141;border-radius:8px;gap:10px}
    .jarvis-page .jarvis-file-row label{display:flex;align-items:center;overflow-wrap:anywhere;min-width:0}
    .jarvis-page .jarvis-file-row button{flex:none}
    @media(max-width:650px){.jarvis-page{width:calc(100% - 24px);padding-top:14px}.jarvis-page .settings-layout nav{border-right:0;border-bottom:1px solid #202a37;padding:0 0 12px;flex-direction:row}.jarvis-page .jarvis-settings-card{padding:16px}.jarvis-page-head h1{font-size:21px}}
    @media(max-height:720px){.jarvis-v7 .sidebar .jarvis-op-nav>.rail-action{min-height:30px;padding-block:4px}.jarvis-v7 .sidebar .jarvis-op-nav{margin:3px 0;padding:4px 0}}
    </style></head>""")
    replace('</head>',"""<style>
    .jarvis-settings-card{display:grid;gap:14px;align-content:start}
    .jarvis-settings-card>h3{margin:0}
    .jarvis-settings-card>label{display:flex;align-items:center;gap:9px;flex-wrap:wrap}
    .jarvis-settings-card>label:has(input:not([type=checkbox])){display:grid}
    .jarvis-settings-card>h4{padding-top:12px;border-top:1px solid #263141}
    .jarvis-settings-card>button{justify-self:start}
    .jarvis-settings-card>details{border-top:1px solid #263141;padding-top:10px}
    .jarvis-settings-card>details summary{cursor:pointer;color:#bcd3ef;font-size:13px}
    .jarvis-settings-card>details .jarvis-native-panel{padding-top:12px}
    </style></head>""")
    replace('</head>',"""<style>
.jarvis-page{width:min(860px,100% - 48px);padding:22px 0 28px;gap:18px;color:#e0e4eb}
.jarvis-page-head{border-color:#292d34;padding-bottom:13px}.jarvis-page-head h1{font-size:24px}
.jarvis-page .jarvis-settings-card,.jarvis-page .jarvis-dock>div:not([hidden])>.jarvis-native-panel,.jarvis-page .jarvis-dock>.jarvis-native-panel{background:transparent;border:0;border-radius:0;padding:0}
.jarvis-page .jarvis-native-panel{gap:12px}.jarvis-page .jarvis-native-panel button{min-height:32px;padding:6px 11px;background:#161a21;border-color:#303641}
.jarvis-page .jarvis-native-panel .primary-button{background:#c9ddf8;color:#131b25;border-color:#c9ddf8;font-weight:600;border-radius:20px}
.jarvis-page .jarvis-native-panel .quiet-button{background:transparent}
.clean-thread{display:flex;flex-direction:column;gap:22px;min-height:32px}.clean-turn{display:flex;flex-direction:column;gap:12px;min-width:0}.clean-user{align-self:flex-end;max-width:85%;white-space:pre-wrap;overflow-wrap:anywhere;padding:10px 16px;background:#1b222d;border-radius:17px;color:#e5edf8}.clean-answer{min-width:0;overflow-wrap:anywhere;line-height:1.65}
.clean-composer{border:1px solid #3a424e;border-radius:19px;background:#13171e;padding:10px 12px;display:grid;gap:5px}.jarvis-page .clean-composer textarea{resize:vertical;min-height:52px;border:0;background:transparent;padding:8px;outline:none}.clean-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.clean-row>input{flex:1;min-width:120px}.clean-composer .clean-row{justify-content:flex-end}.clean-muted{margin:0;color:#9da8b5!important}
.clean-record,.clean-file,.record{display:flex;gap:8px;align-items:center;justify-content:space-between;border-bottom:1px solid #292d34;padding:10px 0;min-width:0;overflow-wrap:anywhere}.clean-record>div,.clean-file>div{min-width:0}.clean-search{display:flex;gap:8px;align-items:center}.clean-search input{flex:1}.clean-search button{flex:none}
.quiet-details{border-top:1px solid #292d34;padding:12px 0}.quiet-details summary{cursor:pointer;color:#afbbca;font-size:13px}.quiet-details[open] summary{margin-bottom:12px}.scope-fields{display:grid;gap:10px}.scope-fields .check-row{display:flex;align-items:center;gap:8px}.hash{font-family:monospace;font-size:11px;overflow-wrap:anywhere}.jarvis-page .jarvis-native-panel dl{margin:0}.jarvis-page .jarvis-native-panel dd{margin:0 0 8px}.clean-memory{display:grid;gap:5px;padding:9px 0;border-bottom:1px solid #292d34}.clean-memory p{white-space:pre-wrap;margin:0}
.jarvis-page .settings-layout nav button{border-radius:7px}.jarvis-page .settings-body{gap:12px}.jarvis-page .settings-body>p{margin:0}.jarvis-page .settings-body>h3{margin:0 0 4px}
@media(max-width:650px){.jarvis-page{width:calc(100% - 24px);padding-top:14px}.clean-file,.clean-record{flex-wrap:wrap}.clean-user{max-width:94%}}
</style></head>""")
    replace('</head>',"""<style>
    .chat-modes{display:flex;gap:4px;align-items:center;min-width:0}
    .composer .chat-modes button{display:flex;align-items:center;gap:5px;height:31px;padding:5px 8px;border:1px solid transparent;border-radius:18px;background:transparent;color:#9eaabc;font-size:12px}
    .composer .chat-modes button.mode-selected{background:#273448;border-color:#3c4d64;color:#dce9fa}
    .composer .chat-modes button:hover{background:#242c39;color:#e3ecfa}
    .composer .chat-modes button:focus-visible,.provider-key-link:focus-visible{outline:2px solid #91b8ff;outline-offset:2px}
    .composer .chat-modes button:disabled{opacity:.5}
    .provider-actions{display:flex;align-items:center;gap:12px;flex-wrap:wrap;justify-content:flex-end}
    .provider-actions .configured-label{font-size:12px;color:#99c6ad}
    .provider-key-link{color:#b2cbee;border:1px solid #384456;border-radius:7px;padding:6px 10px;font-size:12px;white-space:nowrap;text-decoration:none}
    .provider-key-link:hover{background:#202b39}
    .engineering-proof p{white-space:pre-wrap;overflow-wrap:anywhere}.engineering-proof pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:300px;overflow:auto}
    @media(max-width:520px){.composer .chat-modes button{padding:4px 5px}.composer .chat-modes button span{display:none}.provider-actions{justify-content:flex-start}}
    </style></head>""")
    replace('onClick:()=>d(at),children:at},at))','onClick:()=>d(at),children:at==="Permissions"?"Privacy & permissions":at},at))')
    replace('className:"settings-body jarvis-settings-card",children:[F.jsx("h3",{children:c})','className:"settings-body jarvis-settings-card",children:[F.jsx("h3",{children:c==="Permissions"?"Privacy & permissions":c})')
    replace('F.jsx(WP,{result:at.result,run:xe=>Ue(!1,!1,xe),disabled:Ee})','(!at.result?.evidence&&!at.result?.engineering_job)&&F.jsx(WP,{result:at.result,run:xe=>Ue(!1,!1,xe),disabled:Ee})')
    replace('at.result!=null&&JSON.stringify(at.result)','!at.result?.evidence&&!at.result?.engineering_job&&at.result!=null&&JSON.stringify(at.result)')
    replace('</head>',"""<style>
    .artifact-list{display:grid;gap:6px;margin:12px 0;color:#d7dfeb}.artifact-list>strong{font-size:13px;color:#a2b1c5;font-weight:500}
    .artifact-card{border:1px solid #2b3645;border-radius:10px;background:#11161e;padding:8px 12px;min-width:0}
    .artifact-line{display:flex;align-items:center;justify-content:space-between;gap:12px}.artifact-line button{font-size:12px;border-radius:6px;padding:6px 8px;color:#b7cee9}.artifact-line .artifact-name{font-size:13px;text-align:left;overflow-wrap:anywhere;min-width:0;flex:1;color:#e0e8f2}
    .artifact-line button:hover{background:#202c3b}.artifact-card pre{white-space:pre-wrap;overflow-wrap:anywhere;max-height:260px;overflow:auto;font-size:12px;color:#c5d6e8}
    .jarvis-page .jarvis-settings-card>label{display:flex;gap:10px;align-items:center;justify-content:space-between;padding:12px 0;border-bottom:1px solid #2c323b}.jarvis-page .jarvis-settings-card>label input:not([type=checkbox]){max-width:55%}.jarvis-page .jarvis-settings-card>label input[type=checkbox]{accent-color:#7daee9;width:18px;height:18px;flex:none}
    .jarvis-page .settings-body>h4{font-size:14px;margin:15px 0 0}.jarvis-page .settings-body>p{font-size:13px;color:#a6b2c2;line-height:1.6}
    </style></head>""")
    replace("</head>", '<style>\n/* Premium presentation layer: no changes to native execution or consent. */\n.jarvis-v7 .workspace,.jarvis-v7 .topbar{background:#111315}\n.jarvis-v7 .sidebar.rail-expanded,.jarvis-v7 .sidebar.rail-compact{background:#191b1e;border-color:#292c30}\n.jarvis-v7 .sidebar.rail-expanded{width:248px;padding:16px 12px}\n.jarvis-v7 .sidebar .jarvis-op-nav{border-color:#303338}\n.jarvis-v7 .sidebar .jarvis-op-nav>.rail-action{color:#c9cdd2;border-radius:9px}\n.jarvis-v7 .sidebar .jarvis-op-nav>.rail-action[aria-current=page]{background:#30343a;border-color:#3b4149;box-shadow:none;color:#f4f5f7}\n.jarvis-v7 .sidebar .sidehistory button{padding:9px 10px;border-radius:8px;color:#c3c7cd}\n.jarvis-v7 .sidebar .sidehistory button:hover{background:#292d32}\n.jarvis-v7 .topbar{border-bottom:1px solid #24272b;padding-inline:24px}\n.jarvis-v7.view-chat .conversation,.jarvis-v7 .conversation{max-width:800px;line-height:1.7}\n.jarvis-v7 .userbubble{background:#292d34;border:1px solid #343942;border-radius:20px;padding:12px 17px}\n.jarvis-v7 .answer{color:#e5e7eb;line-height:1.75;overflow-wrap:anywhere}\n.jarvis-v7 .composer,.jarvis-v7.view-chat .composer{max-width:800px;background:#202327;border:1px solid #41464d;border-radius:24px;padding:13px 16px;box-shadow:0 8px 28px #0003}\n.jarvis-v7 .composer:focus-within{border-color:#8298b5}\n.jarvis-v7 .composer .voice{background:#353b44;color:#f1f3f6}\n.jarvis-v7 .composer .send:not(:disabled){background:#e4eaf2;color:#171b20}\n.jarvis-page{width:min(920px,100% - 48px);padding:32px 0;gap:24px}\n.jarvis-page-head{border-color:#30343a;padding-bottom:18px}\n.jarvis-page-head h1{font-size:28px;letter-spacing:-.035em}\n.jarvis-page .settings-layout{grid-template-columns:170px minmax(0,1fr);gap:28px}\n.jarvis-page .settings-layout nav{border-color:#30343a}\n.jarvis-page .settings-layout nav button[aria-pressed=true]{background:#30343a;border-color:#40464f;box-shadow:none;color:#f0f2f5}\n.jarvis-page .settings-body{gap:16px}\n.jarvis-page .jarvis-settings-card>label{padding:15px 0;border-color:#30343a}\n.jarvis-page input:not([type=checkbox]),.jarvis-page textarea,.jarvis-page select{background:#1c1f23;border-color:#393e45;color:#e8eaed}\n.jarvis-page .jarvis-native-panel button,.provider-key-link{background:#25292e;border-color:#3a4048;color:#e1e5eb;border-radius:8px}\n.jarvis-page .jarvis-native-panel button:hover,.provider-key-link:hover{background:#363c44}\n.clean-record,.clean-memory{padding:15px 0;border-color:#30343a}\n.clean-memory p{line-height:1.65;color:#e0e3e8}\n.clean-file{padding:10px 12px;border:1px solid #30343a;border-radius:10px;background:#1a1d21;gap:12px}\n.clean-file:hover{border-color:#535d6b}.clean-file .file-name strong{font-size:14px;font-weight:500}.clean-file small{color:#a4adb9;font-size:12px;margin-top:4px}\n.clean-preview{background:#191c20;border:1px solid #353b43;border-radius:12px;padding:14px}.clean-preview pre{background:#101214;padding:14px;border-radius:8px;font-family:Consolas,monospace;max-height:45vh;overflow:auto}\n.artifact-card{background:#1c2025;border-color:#3a424d;padding:12px 14px}.jarvis-proof{border-left:2px solid #657c99;padding:8px 12px;background:#191d22;border-radius:0 9px 9px 0}\n.jarvis-markdown pre{background:#191c20;border:1px solid #333941;border-radius:12px;padding:14px;overflow:auto}.jarvis-markdown a{color:#a9c9f3}\n.jarvis-v7 button:focus-visible,.jarvis-v7 a:focus-visible{outline:2px solid #a5c6f2;outline-offset:2px}\n@media(max-width:650px){.jarvis-page{width:calc(100% - 24px);padding:18px 0}.jarvis-page .settings-layout{display:flex;flex-direction:column;gap:16px}.jarvis-page .settings-layout nav{width:100%;border-right:0}.jarvis-v7 .topbar{padding-inline:12px}.clean-file{flex-wrap:wrap}.jarvis-page .jarvis-settings-card>label input:not([type=checkbox]){max-width:100%}}\n</style></head>')
    return html
