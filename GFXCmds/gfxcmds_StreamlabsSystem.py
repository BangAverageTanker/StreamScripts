#---------------------------------------
# Import Libraries
#---------------------------------------
import sys
import os
import codecs
import clr
import time
import json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#---------------------------------------
# Script Information
#---------------------------------------
ScriptName = "GFXCommands"
Website = ""
Description = "Graphical Commands."
Creator = "Slimez40k/BangAverageTanker"
Version = "1.0.0"

#---------------------------------------
# Set Variables
#---------------------------------------
command = "gfx"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Graphical Shout Out Command - SHows streamers profile pic on screen (OBS)"

useBoth = True
isFromTwitch = True
isFromDiscord = True
isFromBot = False
showHelpAndQuit = False
channelName = ""

obsScene = ""
obsSourceGroup = ""
playAudio = True
obsActiveScenes = []
obsActiveScenesCloseTime = []

alertLastTime = [time.localtime(),time.localtime(),time.localtime(),time.localtime(),time.localtime(),time.localtime()]
globalAlertLastTime = time.localtime()

doInit =  True
iterations = 1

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
	global isFromTwitch
	global isFromDiscord
	global showHelpAndQuit
	global command
	global tickMessage
	global lastTime
	global iterations
 
	if (data.IsChatMessage()):
		if (checkPermissionToRun(data)):
			if(not useBoth):
				isFromTwitch = data.IsFromTwitch()
				isFromDiscord = data.IsFromDiscord()
			else:
				isFromTwitch = useBoth
				isFromDiscord = useBoth
			parseParameters(data)
			if(showHelpAndQuit):
				showHelp()
			else:
				#sendMessage("doGFXCommand")
				doGFXCommand(data)
	#else:
	#	if (tickMessage):
	#			
	#	else:
	#		Parent.SendTwitchMessage(command+":Execute:"+data)
	return
 
#---------------------------------------h
# [Required] Tick Function
#---------------------------------------
def Tick():
    CloseActive() ;
    return
				
def parseParameters(data):
	return

	
def checkPermissionToRun(data):

    global command
    global commandPermission
    global commandInfo
    thisCommand = data.GetParam(0).lower() ;
	
    result = (thisCommand == "!kyrie") or (thisCommand == "!dangit") ;
    ## result = result and not Parent.IsOnCooldown(ScriptName, command)
    ## result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
    return result
	
def showHelp():
    return

def sendMessage(message):
    if(isFromTwitch):
        Parent.SendTwitchMessage(message)

    if(isFromDiscord):
        Parent.SendDiscordMessage(message)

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


def callback(jsonString):
    # Return the Json String that OBS returns
    #Parent.Log(ScriptName, "callback:"+jsonString)
    return

def viewReadmeTxt():
    ReadMeFile = os.path.join(os.path.dirname(__file__),"README.txt")
    os.startfile(ReadMeFile)
    return
	
def viewReleaseNotes():
    ReadMeFile = os.path.join(os.path.dirname(__file__),"ReleaseNotes1.0.0.docx")
    os.startfile(ReadMeFile)
    return
#---------------------------
#   [Optional] ScriptToggled (Notifies you when a user disables your script or enables it)
#---------------------------
def ScriptToggled(state):
	global tickMessage
	return


#---------------------------
#   MAIN COMMAND!!!
#---------------------------	
def doGFXCommand(data):
    global playAudio
    global obsSourceGroup
    global obsScene
	
    #sendMessage("obsScene:"+obsScene)
    Parent.SetOBSCurrentScene(obsScene, callback)
    
    obsSource = data.GetParam(0).lower().replace('!','') ;
    
    #sendMessage("obsSource:"+obsSource)
    
    if (playAudio == True):
        Parent.SetOBSMute(obsSource,False,callback);
    else:
        Parent.SetOBSMute(obsSource,True,callback);
        
    Parent.SetOBSSourceRender(obsSource, True, obsScene, callback)
    SetActive(obsSource, 8) ;
    return

def doShowScene2(obsSourceGroup, obsScene):
	
	Parent.SetOBSSourceRender(obsSourceGroup, True, obsScene, callback)	
	return
	
def doHideScene2(obsSourceGroup, obsScene):
	
	Parent.SetOBSSourceRender(obsSourceGroup, False, obsScene, callback)
	return

#---------------------------------------
# Set and alert as active and 
# add close time
#---------------------------------------
def SetActive (scene, closeTime):
    
    global obsActiveScenes
    global obsActiveScenesCloseTime
    
    currentActiveScenes = len(obsActiveScenes) ;
    
    if (scene not in obsActiveScenes) :
        obsActiveScenes.append(scene) ;
        t = time.localtime();
        closeAlertTime=time.mktime(t)+closeTime ;
        obsActiveScenesCloseTime.append(closeAlertTime) ;
    else:
        Parent.Log(ScriptName, "Scene already Active: [%s]" % (scene));
    return
        
#-------------------------------------------
# close any active screns that need closing
#-------------------------------------------
def CloseActive ():
    
    global obsScene
    global obsActiveScenes
    global obsActiveScenesCloseTime
    
    currentActiveScene = 0;
    while (currentActiveScene < len(obsActiveScenes)):
        t = time.localtime()
        tInSecs = time.mktime(t)    
        if (tInSecs > obsActiveScenesCloseTime[currentActiveScene]):
            Parent.SetOBSSourceRender(obsActiveScenes[currentActiveScene], False, obsScene, callback)
            obsActiveScenesCloseTime.pop(currentActiveScene) ;
            obsActiveScenes.pop(currentActiveScene) ;
        else:
            currentActiveScene += 1
    return

#---------------------------------------
# Load the settings from JSON
#---------------------------------------
def ReloadSettings(jsonData):
	global playAudio
	global obsSourceGroup
	global obsScene
	
	Parent.Log(ScriptName, "Reloading settings")
	parsedData = json.loads(jsonData)
   	  
	if("playAudio" in parsedData):
		playAudio = parsedData["playAudio"]
	if("obsScene" in parsedData):
		obsScene = parsedData["obsScene"]
	if("obsSourceGroup" in parsedData):
		obsSourceGroup = parsedData["obsSourceGroup"]
	  
	Parent.Log(ScriptName, "Reloading finished")
	return

