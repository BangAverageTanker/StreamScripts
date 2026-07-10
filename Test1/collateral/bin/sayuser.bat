@echo off
setlocal ENABLEDELAYEDEXPANSION
rem 
rem These next 3 lines need localising!!!
rem 
cd /d C:\Users\the_s\AppData\Roaming\Streamlabs\Streamlabs Chatbot\Services\Scripts\Test1\collateral\Audio\Users\%2\
e:\bin\voice.exe /n "Microsoft David Desktop" %2 /o %2
c:\bin\ffmpeg.exe -i %2 %1
del %2
if errorlevel 1 (echo Build failed) else (echo Build Succeeded)