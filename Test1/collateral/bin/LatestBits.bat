@echo off
setlocal enabledelayedexpansion

REM Get script directory and switch to it
cd /d "%~dp0/../../../"

REM Generate UTC timestamp in ISO format
for /f %%i in ('powershell -NoProfile -Command "Get-Date -Format yyyy-MM-ddTHH:mm:ss.0Z"') do set TIME=%%i

REM Call Twitch API
curl -s -X GET "https://api.twitch.tv/helix/bits/leaderboard?count=2&period=week&started_at=%TIME%" ^
-H "Authorization: Bearer epg3w48rryid5tbbz9fxwuzg928dxk" ^
-H "Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm" > LatestBits.json

REM Read status field using jq
for /f %%i in ('c:\bin\jq .status LatestBits.json') do set STATUS=%%i

if "%STATUS%"=="null" (

    REM Extract latest user name
    c:\bin\jq -r ".data[0].user_name" LatestBits.json > IsLatest.txt

    REM Check if result is not null
    findstr /x "null" IsLatest.txt >nul
    if errorlevel 1 (
        if exist LatestBits.txt del /f /q LatestBits.txt
        move /y IsLatest.txt LatestBits.txt >nul
    ) else (
        del /f /q IsLatest.txt
    )

    type LatestBits.txt
)

endlocal