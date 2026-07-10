#---------------------------------------
# Import Libraries
#---------------------------------------
import sys
import os
import codecs
import clr
import time
import json
import datetime
#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#---------------------------------------
# Script Information
#---------------------------------------
ScriptName = "!zg - Z D B Guess"
Website = ""
Description = "Zero Damage Bingo Guess Program"
Creator = "Slimez40k"
Version = "0.0.4"

#---------------------------------------
# Set Variables
#---------------------------------------
command = "!zg"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Zero Damage Bingo user guess command"

showHelpAndQuit = False

#---------------------------------------
# Intialize Data (Only called on Load)
#---------------------------------------
def Init():
    loadSettingsFile(__file__, filename='settings.json')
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
                doZBGGuess(data)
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
    return

def parseParameters(data):
    global showHelpAndQuit
    showHelpAndQuit = False
    paramCount = data.GetParamCount()
    Log(ScriptName, "paramCount: (%d)" % (paramCount))
    ##Parent.Log(ScriptName, "paramCount: (%d)" % (paramCount))
    if (paramCount < 2):
        showHelpAndQuit = True 
    else:
        if (data.GetParam(1).lower() == "help"):
            showHelpAndQuit = True 
        else:
            validGuess(data)
    return

def checkPermissionToRun(data):
    result = data.GetParam(0).lower() == command
    result = result and not Parent.IsOnCooldown(ScriptName, command)
    ## result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
    return result

def doZBGGuess(data):
    guess = data.GetParam(1)
    #command = "k:\\bin\\zdbg.bat "+ data.User +" "+guess
    command = os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"zdbg.bat")+" "+ data.User +" "+guess
    Parent.Log(ScriptName, "command:"+command)
    stream = os.popen(command)
    output = stream.read()
    message = output.strip()
    sendMessage(message)
    
    return

def showHelp():
    sendMessage("!zg <guess>")
    sendMessage("input a guess when Zero Damage Bingo is being played")
    sendMessage("<guess> must be a numeric number between 0 and 30")
	
    return

def validGuess(data):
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
    Parent.Log(ScriptName, message)
    return
	
def loadSettingsFile(base, filename):
    try:
        with codecs.open(os.path.join(os.path.dirname(base), filename), encoding='utf-8-sig') as jsonData:
            ReloadSettings(jsonData.read())
            return
    except Exception as e:
        Parent.Log(ScriptName, "Error loading %s: %s" % (filename, str(e)))
        return

def Log(ScriptName, message):
    Parent.Log(ScriptName, "[%s] - %s" % (datetime.datetime.now().strftime("%Y%m%d %H:%M:%S"), message)) ;
    return