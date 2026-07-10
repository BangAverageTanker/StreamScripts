#---------------------------------------
# Import Libraries
#---------------------------------------
import sys
import os
import codecs
import clr
import time
import json
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#---------------------------------------
# Script Information
#---------------------------------------
ScriptName = "!zdb - Z D B Control"
Website = ""
Description = "Zero Damage Bingo Control Program"
Creator = "Slimez40k"
Version = "0.0.2"

#---------------------------------------
# Set Variables
#---------------------------------------
command = "!zdb"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Auto Shout Out Command - compares channel users to a known list of streamers"
showHelpAndQuit = False
startZDB = False
stopZDB = False
runningZDB = False
ZDBRunTime = 30
stopZDBTime = time.mktime(time.localtime())

#---------------------------------------
# Intialize Data (Only called on Load)
#---------------------------------------
def Init():
    #loadSettingsFile(__file__, filename='settings.json')
    return
 
#---------------------------------------
# Execute Data / Process Messages
#---------------------------------------
def Execute(data):
    global startZDB
    if (data.IsChatMessage()):
        if (checkPermissionToRun(data)):
            parseParameters(data)
            if(showHelpAndQuit):
                showHelp()
            else:
                # doZBGShow()
				startZDB = True
    return
 
#---------------------------------------h
# [Required] Tick Function
#---------------------------------------
def Tick():
	doZBGTick()
	return
	
#---------------------------------------
# Load the settings from JSON
#---------------------------------------
def ReloadSettings(jsonData):
	
    Parent.Log(ScriptName, "Reloading settings")

    parsedData = json.loads(jsonData)
   	  
    coolDownTime = countDownTime * 10

    Parent.Log(ScriptName, "Reloading finished")
    return

def parseParameters(data):
    global showHelpAndQuit
    showHelpAndQuit = False
    paramCount = data.GetParamCount()
    ##if (paramCount > 2):
    ##    showHelpAndQuit = True 
    ##else:
    ##    if (data.GetParam(1).lower() == "help"):
    ##        showHelpAndQuit = True 
    ##    else:
    ##        validGuess(data)
    return

def checkPermissionToRun(data):
    global command
    result = data.GetParam(0).lower() == command
    result = result and not Parent.IsOnCooldown(ScriptName, command)
    result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
    return result

def doZBGShow():
    sendMessage("Zero Damage Bingo!!")
    Parent.SetOBSSourceRender("ZBG_Winner", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_OhNo", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_WeHaveAWinner", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_Cheering", False, "2 WOT Stream", callback)
    # command = "k:\\bin\\zdb.bat "
    command = os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"zdbs.bat")
    stream = os.popen(command)
    time.sleep(1)
    Parent.SetOBSSourceRender("ZBG_Play", True, "2 WOT Stream", callback)
    sendMessage(" -+- start guessing -+- ")
    result = Parent.PlaySound("H:\Data\BangAverageTanker\MyCustomSounds\zdb_cd.mp3", 1.0)

    return

def doZBGTick():
	global startZDB
	global stopZDB
	global runningZDB
	global stopZDBTime
	global ZDBRunTime
	global isFromTwitch

	if startZDB:
		StartZDB()
		runningZDB = True
		stopZDB = False
		startZDB = False
		stopZDBTime=time.mktime(time.localtime())+ZDBRunTime
		isFromTwitch = True


	if  stopZDB:
		sendMessage("-+- No more guessing -+-")
		StopZDB()
		runningZDB = False
		stopZDB = False
		startZDB = False
		
	if runningZDB:
		tInSecs = time.mktime(time.localtime())
		if (tInSecs > stopZDBTime):
			stopZDB = True
			runningZDB = False
	return


def callback(jsonString):
    # Return the Json String that OBS returns
    return
   
def showHelp():
    
    return

def sendMessage(message):
    Parent.SendTwitchMessage(message)
    Parent.Log(ScriptName, message)
    return

def StartZDB():
    global isFromTwitch
    isFromTwitch = True 
    doZBGShow()
    return


def StopZDB():
	global isFromTwitch
	isFromTwitch = True
	command = os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"zdbe.bat")
	stream = os.popen(command)
	##output = stream.read()
	##message = output.rstrip()
	##sendMessage(message)
	return
	
def HideZDB():
    global isFromTwitch
    isFromTwitch = True 
    Parent.SetOBSSourceRender("ZBG_Winner", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_OhNo", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_WeHaveAWinner", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_Cheering", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_Play", False, "2 WOT Stream", callback)
    return
	
def loadSettingsFile(base, filename):
    try:
        with codecs.open(os.path.join(os.path.dirname(base), filename), encoding='utf-8-sig') as jsonData:
            ReloadSettings(jsonData.read())
            return
    except Exception as e:
        Parent.Log(ScriptName, "Error loading %s: %s" % (filename, str(e)))
        return
