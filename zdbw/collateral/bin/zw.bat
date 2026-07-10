@echo off
REM
REM Version History
REM ----------------
REM 0.1   Initial version
REM 0.2   Fixed issue with numerics in names
REM 0.3   Fixed k: ro E: issue 
REM 
cls
setlocal ENABLEDELAYEDEXPANSION
set zdbg_Guess=%1
set zdbg_LockFile=%TEMP%\zdbg_lockfile
set zdb_RunFile=%TEMP%\zdb_runfile
set zdb_Folder=h:\Apache24\htdocs\bangaverage\zdb\
set file="h:\Apache24\htdocs\bangaverage\zdb\zbg_winner.html"
set ifile="h:\Apache24\htdocs\bangaverage\zdb\zbg_winner_img.html"
set wfile="h:\Apache24\htdocs\bangaverage\zdb\zbg_winner_img.winner"
set nfile="h:\Apache24\htdocs\bangaverage\zdb\zbg_winner_img.nowinner"
set maxbytesize=1
set size=

rem if not exist %zdbg_LockFile% (
rem   goto :eof
rem )
REM
REM ZBG Running
REM
cd /d %zdb_Folder%
del %zdbg_LockFile% %zdb_RunFile% %file%
REM
REM Find the winner.
REM
e:\bin\grep "/ %zdbg_Guess% " guesses.html | e:\bin\head -1 | e:\bin\cut -d"/" -f 1 > %file%

call :setsize %file%

del %ifile% > nul
if %size% LSS %maxbytesize% (
	echo |set /p="No winner this time!!"
	type %nfile% > %ifile%
) ELSE (
	type %file%
	type %wfile% > %ifile%
)	
cd /d k:\bin
goto :eof

:setsize
set size=%~z1
goto :eof