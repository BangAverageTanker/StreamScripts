@echo off
cls
setlocal ENABLEDELAYEDEXPANSION
set zdbg_Guess=%1
set zdbg_LockFile=%TEMP%\zdbg_lockfile
set zdb_RunFile=%TEMP%\zdb_runfile
set zdb_Folder=h:\Apache24\htdocs\bangaverage\zdb\
set wfile="h:\Apache24\htdocs\bangaverage\zdb\zbg_winner.html"
set wblank="h:\Apache24\htdocs\bangaverage\zdb\zbg_winner.blank"
set gfile="h:\Apache24\htdocs\bangaverage\zdb\guesses.html"
set gblank="h:\Apache24\htdocs\bangaverage\zdb\guesses.blank"

if exist %zdb_RunFile% (
	goto :eof
)
REM
REM ZBG Running
REM
cd /d %zdb_Folder%
del %zdbg_LockFile% %zdb_RunFile% %wfile% %gfile% 
type %wblank% > %wfile%
type %gblank% > %gfile%
echo "ZBG Is Running" > %zdb_RunFile%
cd /d k:\bin
goto :eof
