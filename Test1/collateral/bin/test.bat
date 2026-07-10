@echo off
setlocal ENABLEDELAYEDEXPANSION
rem C:\Windows\System32\wsl.exe --list --running
rem C:\Windows\System32\wsl.exe /mnt/e/bin/create_user.sh %1 %2
cd /d C:\Users\the_s\AppData\Roaming\Streamlabs\Streamlabs Chatbot\Services\Scripts\Test1\collateral\Audio
e:\bin\voice.exe /n "Microsoft David Desktop" %2 /o %2
c:\bin\ffmpeg.exe -i %2 %1
del %2
if errorlevel 1 (echo Build failed) else (echo Build Succeeded)
rem echo |set /p="MP3-File: %1"
rem echo |set /p="User: %2"