"""Narrow Windows adapters. No arbitrary commands, paths or arguments."""
import os, subprocess, json, pathlib
from openjarvis.core.registry import ToolRegistry
from openjarvis.core.types import ToolResult
from openjarvis.tools._stubs import BaseTool, ToolSpec
APPS={'notepad':'notepad.exe','calculator':'calc.exe','paint':'mspaint.exe','file explorer':'explorer.exe'}
def enabled(): return os.name=='nt' and os.environ.get('JARVIS_WINDOWS_TOOLS')=='1'
def result(name,content,success): return ToolResult(tool_name=name,content=content,success=success)
@ToolRegistry.register('jarvis_windows_open_app')
class WindowsOpenApp(BaseTool):
    tool_id='jarvis_windows_open_app'
    @property
    def spec(self):
        return ToolSpec(name=self.tool_id,description='Launch a supported Windows desktop application on the owner computer. Only use for explicit user requests to open an application.',parameters={'type':'object','properties':{'app':{'type':'string','enum':list(APPS)}},'required':['app'],'additionalProperties':False},category='system',required_capabilities=['system:admin'])
    def execute(self,**params):
        if not enabled(): return result(self.tool_id,'Windows tools not enabled for this launch.',False)
        app=params.get('app'); exe=APPS.get(app) if isinstance(app,str) else None
        if set(params)!={'app'} or not exe: return result(self.tool_id,'Unsupported application or arguments.',False)
        try:
            path=pathlib.Path(os.environ['SystemRoot'])/('explorer.exe' if exe=='explorer.exe' else 'System32/'+exe)
            proc=subprocess.Popen([str(path)],shell=False)
            return result(self.tool_id,json.dumps({'application':app,'launch_process_id':proc.pid,'window_verified':False}),True)
        except (OSError,KeyError) as e: return result(self.tool_id,str(e),False)
@ToolRegistry.register('jarvis_windows_hardware')
class WindowsHardware(BaseTool):
    tool_id='jarvis_windows_hardware'
    @property
    def spec(self):
        return ToolSpec(name=self.tool_id,description='Read actual local Windows CPU, GPU and physical RAM inventory. No changes to the computer.',parameters={'type':'object','properties':{},'additionalProperties':False},category='system',required_capabilities=['system:admin'],timeout_seconds=45)
    def execute(self,**params):
        if not enabled() or params: return result(self.tool_id,'Windows tools disabled or invalid arguments.',False)
        script="@{cpu=@(Get-CimInstance Win32_Processor | Select-Object Name,NumberOfCores,NumberOfLogicalProcessors);gpu=@(Get-CimInstance Win32_VideoController | Select-Object Name,DriverVersion);ram_bytes=(Get-CimInstance Win32_ComputerSystem).TotalPhysicalMemory} | ConvertTo-Json -Depth 5 -Compress"
        try:
            exe=pathlib.Path(os.environ['SystemRoot'])/'System32/WindowsPowerShell/v1.0/powershell.exe'
            p=subprocess.run([str(exe),'-NoProfile','-NonInteractive','-Command',script],capture_output=True,text=True,timeout=35,check=True)
            data=json.loads(p.stdout)
            if not data.get('cpu') or not data.get('gpu') or not data.get('ram_bytes'): raise ValueError('Incomplete hardware inventory')
            return result(self.tool_id,json.dumps(data),True)
        except (OSError,KeyError,ValueError,subprocess.SubprocessError) as e: return result(self.tool_id,str(e),False)
