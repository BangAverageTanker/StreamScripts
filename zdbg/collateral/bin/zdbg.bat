@echo off
rem c:\windows\system32\wsl.exe /mnt/k/bin/zdbg.sh %1 %2
rem IF %ERRORLEVEL% NEQ 0 ( 
rem    echo "An Error Occured:"  %ERRORLEVEL%
rem )
cls
setlocal ENABLEDELAYEDEXPANSION
set zdbg_UserName=%1
set zdbg_Guess=%2
set zdbg_LockFile=%TEMP%\zdbg_lockfile
set zdb_RunFile=%TEMP%\zdb_runfile
set zdb_Folder=h:\Apache24\htdocs\bangaverage\zdb\

if exist %zdb_RunFile% (
	REM
	REM ZBG Running
	REM
	cd /d %zdb_Folder%
	:guessloop
	if exist %zdbg_LockFile% (
		echo|set /p="sleeping"
		timeout /T 1 /NOBREAK > nul
		goto :guessloop
	)
	echo Lock > %zdbg_LockFile%
	REM
	REM Check if user has changed his guess and if its valid still
	REM
	REM already_guessed=`grep $zdbg_UserName guesses.html | wc -l`
	find /C "%zdbg_UserName% /" guesses.html > nul
	IF !ERRORLEVEL! NEQ 0 ( 
		echo |set /p="%zdbg_UserName% has guessed %zdbg_Guess% !!"
	) else (
		rem grep -v $zdbg_UserName guesses.html >| guesses.new
		type guesses.html | find /V "%zdbg_UserName% /" > guesses.new
		del guesses.html
		rename guesses.new guesses.html
		REM echo |set /p="%zdbg_UserName% has guessed %zdbg_Guess% !!"
		echo |set /p="%zdbg_UserName% changed their guess to %zdbg_Guess% !!"
	)
	echo |set /p="%zdbg_UserName% / %zdbg_Guess% <br>" >> guesses.html
	echo. >> guesses.html
	del %zdbg_LockFile% > nul
) else (
	echo |set /p="Zero Damage Bingo is not currently being played!"
)
cd /d k:\bin
