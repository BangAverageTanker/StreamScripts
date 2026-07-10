@echo off
cls
set UserName=%1
set Fine=%2
cd "C:\Users\the_s\AppData\Roaming\Streamlabs\Streamlabs Chatbot\Services\Scripts\Test1\collateral\Audio"
rem ..\bin\cmdmp3.exe H:\Data\Music\Conversion\ThunderDirtyLoveHam90.mp3
rem ..\bin\cmdmp3.exe beeep.mp3
rem ..\bin\cmdmp3.exe %UserName%
rem ..\bin\cmdmp3.exe fine1.mp3
start "" /b "C:\Program Files (x86)\MPC-HC\mpc-hc.exe" /minimized /play beeep.mp3 %UserName% %Fine% /close
timeout /T 1 /NOBREAK
start "" /b ..\bin\nircmd.exe win activate title "WoT Client"
cd ..\..
exit
