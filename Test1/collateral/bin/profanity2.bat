@echo off
cls
set UserName=%1
set Fine=%2
set Sound=%3
set Folder=%4
rem 
rem ThIS next line needs localising!!!
rem 
cd /d "C:\Users\the_s\AppData\Roaming\Streamlabs\Streamlabs Chatbot\Services\Scripts\Test1\collateral\Audio\"
c:\bin\ffmpeg  -i beeep.mp3 -i  .\Users\%Folder%\%UserName% -i %Fine% -filter_complex [0:a][1:a]concat=n=3:v=0:a=1 .\Users\%Folder%\%Sound%
