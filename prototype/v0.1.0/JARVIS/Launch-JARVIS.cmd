@echo off
cd /d "%~dp0"
call Start-JARVIS.cmd --model qwen3.5:4b --browser --docker-code --windows-tools %*