#---------------------------------------
# Import Libraries
#---------------------------------------
import sys
import os
import codecs
import clr
import time
import json
import datetime;
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#---------------------------------------
# Script Information
#---------------------------------------
ScriptName = "!zw - Z D B Winner"
Website = ""
Description = "Zero Damage Bingo Winner Program"
Creator = "Slimez40k"
Version = "0.0.3"

#---------------------------------------
# Set Variables
#---------------------------------------
command = "!zw"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Work out and display the Zero Damage Bingo Winner"

showHelpAndQuit = False

#---------------------------------------
# Intialize Data (Only called on Load)
#---------------------------------------
def Init():
    # loadSettingsFile(__file__, filename='settings.json')
    return
 
#---------------------------------------
# Execute Data / Process Messages
#---------------------------------------
def Execute(data):
    if (data.IsChatMessage()):
        if (checkPermissionToRun(data)):
            parseParameters(data)
            if(showHelpAndQuit):
                showHelp()
            else:
                doZBGWinner(data)
    return
 
#---------------------------------------h
# [Required] Tick Function
#---------------------------------------
def Tick():
    return
	
#---------------------------------------
# Load the settings from JSON
#---------------------------------------
def ReloadSettings(jsonData):
	
    Log(ScriptName, "Reloading settings")

    parsedData = json.loads(jsonData)
   	  
    coolDownTime = countDownTime * 10

    Log(ScriptName, "Reloading finished")
    return

def parseParameters(data):
    global showHelpAndQuit
    showHelpAndQuit = False
    paramCount = data.GetParamCount()
    ##if (paramCount > 2):
    ##    showHelpAndQuit = True 
    ##else:
    if (data.GetParam(1).lower() == "help"):
        showHelpAndQuit = True 
    else:
        validWinner(data)
    return

def checkPermissionToRun(data):
    global command
    result = data.GetParam(0).lower() == command
    result = result and not Parent.IsOnCooldown(ScriptName, command)
    ## result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
    return result

def doZBGWinner(data):
    guess = data.GetParam(1) 
    # command = "k:\\bin\\zw.bat "+guess
    command = os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"zw.bat")+" "+guess
    Parent.Log(ScriptName, "command:"+command)
    stream = os.popen(command)
    output = stream.read()
    Parent.Log(ScriptName, "output:"+output);
    message = output.rstrip()
    Parent.SetOBSSourceRender("ZBG_Play", False, "2 WOT Stream", callback)
    Parent.SetOBSSourceRender("ZBG_Winner", True, "2 WOT Stream", callback)
    if (message.strip() == "No winner this time"):
        Parent.SetOBSSourceRender("ZBG_OhNo", True, "2 WOT Stream", callback)
        sendMessage(message.strip())
    else :
        Parent.SetOBSSourceRender("ZBG_WeHaveAWinner", True, "2 WOT Stream", callback)
        Parent.SetOBSSourceRender("ZBG_Cheering", True, "2 WOT Stream", callback)
        sendMessage(message.strip()+ " is the Zero Damage Bingo winner!!!")
    return

def callback(jsonString):
    # Return the Json String that OBS returns
    return
   
def showHelp():
    
    return
	
def validWinner(data):
    global showHelpAndQuit
    try:
        guess = int(data.GetParam(1)) 
    except ValueError:
		showHelpAndQuit = True
    else:
        if (guess < 0 or guess > 30):
            showHelpAndQuit = True

	return

def sendMessage(message):
    Parent.SendTwitchMessage(message)
    Log(ScriptName, message)
    return
	
def loadSettingsFile(base, filename):
    try:
        with codecs.open(os.path.join(os.path.dirname(base), filename), encoding='utf-8-sig') as jsonData:
            ReloadSettings(jsonData.read())
            return
    except Exception as e:
        Log(ScriptName, "Error loading %s: %s" % (filename, str(e)))
        return

def Log(ScriptName, message):
    logfile = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"zbdw_"+datetime.datetime.now().strftime("%Y%m%d")+".log") ;
    f=open(logfile, "a")
    f.write("[%s] - %s \n" % (datetime.datetime.now().strftime("%Y%m%d %H:%M:%S"), message)) ;
    f.close();
    Parent.Log(ScriptName, "[%s] - %s" % (datetime.datetime.now().strftime("%Y%m%d %H:%M:%S"), message)) ;
    return