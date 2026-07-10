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
ScriptName = "Visual Alerts"
Website = ""
Description = "Visual (and Audio) Alerts"
Creator = "Slimez40k/BangAverageTanker"
Version = "2a.0.0"

#---------------------------------------
# Set Variables
#---------------------------------------
command = "!test"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Graphical Shout Out Command - SHows streamers profile pic on screen (OBS)"

useBoth = True
isFromTwitch = True
isFromDiscord = True
isFromBot = False
showHelpAndQuit = False
channelName = ""

globalAlertDelay = 0
displayProfilePic = True
displayText = True
displayFrame = True
playAudio = True
tickMessage = True
alertLastTime = [time.localtime(),time.localtime(),time.localtime(),time.localtime(),time.localtime(),time.localtime()]
globalAlertLastTime = time.localtime()

doInit =  True
iterations = 1

#
# Version 2 Variables
#
alertDisplayed = False
closeAlertTime = time.localtime()
alertObsScene = ["","","","","",""]
alertObsSourceGroup = ["","","","","",""]
alertTextMessage = ["","","","","",""]
alertDesc = ["","","","","",""]
alertDelay = [0,0,0,0,0,0]
alertDisplay = [0,0,0,0,0,0]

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
				doAutoSO()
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
	DoTimedVisualAlerts2()
	return
				
def parseParameters(data):
	return

	
def checkPermissionToRun(data):
	global command
	global commandPermission
	global commandInfo
	
	result = data.GetParam(0).lower() == command
	result = result and not Parent.IsOnCooldown(ScriptName, command)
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
	global alertDesc
	
	if (state):
		Parent.SendTwitchMessage(ScriptName+":Enabled")
		if (alertDesc[1] != ""):
			Parent.SendTwitchMessage(ScriptName+":Alert 1:"+alertDesc[1]+" running") ;
		if (alertDesc[2] != ""):
			Parent.SendTwitchMessage(ScriptName+":Alert 2:"+alertDesc[2]+" running") ;
		if (alertDesc[3] != ""):
			Parent.SendTwitchMessage(ScriptName+":Alert 3:"+alertDesc[3]+" running") ;
		if (alertDesc[4] != ""):
			Parent.SendTwitchMessage(ScriptName+":Alert 4:"+alertDesc[4]+" running") ;
		if (alertDesc[5] != ""):
			Parent.SendTwitchMessage(ScriptName+":Alert 5:"+alertDesc[5]+" running") ;
	else:
		Parent.SendTwitchMessage(ScriptName+":Disabled")
	tickMessage=state
	return
	
def DoTimedVisualAlerts2 ():
	global tickMessage
	global iterations
	
	global globalAlertDelay 
	global globalAlertLastTime
	
	global alertObsScene
	global alertObsSourceGroup
	global alertTextMessage
	global alertDelay
	global alertDisplay
	global alertLastTime
	global alertDesc
	
	global doInit

	# Version 2.0.0 timings
	global alertDisplayed
	global closeAlertTime
		
	# How this Works
	#    Check If Alert Displayed.
	# 	 If Alert Displayed
	#		Check If Display Time Passed?
	#		If Alert Displayed
	#			Close Display
	#			Increment Alter Counter.
	#		else
	#			Do Nothing
	#	Else
	#		Check if the minumem time between ANY alerts has passed.
	#		If time to Display Alert
	# 			Display Current Alert / Send Chat messages
	#		Else
	#			Do Nothing

	if (alertDisplayed):
			t = time.localtime()
			tInSecs = time.mktime(t)
			# Parent.Log(ScriptName, "DoTimedVisualAlerts: checking close %d > %d " % (tInSecs, closeAlertTime))
			if (tInSecs > closeAlertTime):
				doHideScene2(alertObsSourceGroup[iterations], alertObsScene[iterations])
				iterations = iterations + 1
				alertDisplayed = False
				if (iterations > 5 or iterations < 1):
					iterations = 1 
				#end if
			#end if
	else:
		if (tickMessage and globalAlertDelay > 0):
			if (doInit):
				Init()
				doInit=False 		
			#end if
			
			t = time.localtime()
			lastTGlobal = time.mktime(globalAlertLastTime)
			tInSecs = time.mktime(t)
			diffTGlobalInSecs = tInSecs - lastTGlobal
		
			if (diffTGlobalInSecs < globalAlertDelay):
				return
			#end if
			
			globalAlertLastTime = t 
			
			Parent.Log(ScriptName, "DoTimedVisualAlerts: %d seconds passed - checking alert %d" %(globalAlertDelay, iterations))		
		
			# Display Alerts
			# current alert dfined by "iteration"
			if (alertDelay[iterations] > 0):
				lastTInSecs = time.mktime(alertLastTime[iterations])
				diffInSecs = tInSecs - lastTInSecs ;
				#sendMessage ("DoTimedVisualAlerts: lastTInSecs [%d] diffInSecs [%d] alert1Delay [%d]" %(lastTInSecs, diffInSecs, alert1Delay))		
		
				if (diffInSecs >= alertDelay[iterations]):
					if (alertTextMessage[iterations] != ""):
						Parent.SendTwitchMessage(alertTextMessage[iterations])
					#end if
					Parent.Log(ScriptName, "DoTimedVisualAlerts: showing %s / %s for %d secs " % (alertObsSourceGroup[iterations], alertObsScene[iterations], alertDisplay[iterations]) )
					doShowScene2(alertObsSourceGroup[iterations], alertObsScene[iterations])
					alert1LastTime=t
					closeAlertTime=time.mktime(t)+alertDisplay[iterations]
					alertDisplayed = True
					return
				#end if
			else:
				iterations = iterations + 1
				if (iterations > 5 or iterations < 1):
					iterations = 1 
				#end if
			#end if
		#end if
	#end if
	return

def doShowScene2(obsSourceGroup, obsScene):
	
	Parent.SetOBSSourceRender(obsSourceGroup, True, obsScene, callback)	
	return
	
def doHideScene2(obsSourceGroup, obsScene):
	
	Parent.SetOBSSourceRender(obsSourceGroup, False, obsScene, callback)
	return

#---------------------------------------
# Load the settings from JSON
#---------------------------------------
def ReloadSettings(jsonData):
	global globalAlertDelay
	
	global alertObsScene 
	global alertObsSourceGroup 
	global alertTextMessage 
	global alertDelay 
	global alertDesc
	global alertDisplay
	
	Parent.Log(ScriptName, "Reloading settings")
	parsedData = json.loads(jsonData)

	#Global
	if("globalAlertDelay" in parsedData):
		globalAlertDelay = int(parsedData["globalAlertDelay"])
	
	# Alert 1
	if("alert1ObsScene" in parsedData):
		alertObsScene[1] = parsedData["alert1ObsScene"]
	if("alert1ObsSourceGroup" in parsedData):
		alertObsSourceGroup[1] = parsedData["alert1ObsSourceGroup"]
	if("alert1TextMessage" in parsedData):
		alertTextMessage[1] = parsedData["alert1TextMessage"]
	if("alert1Delay" in parsedData):
		alertDelay[1] = int(parsedData["alert1Delay"])
	if("alert1Desc" in parsedData):
		alertDesc[1] = parsedData["alert1Desc"]
	if("alert1Display" in parsedData):
		alertDisplayString = parsedData["alert1Display"]
		if (alertDisplayString == ""):
			alertDisplay[1] = 10
		else:
			alertDisplay[1] = int(alertDisplayString) 
		#end if
		
	# Alert 2
	if("alert2ObsScene" in parsedData):
		alertObsScene[2] = parsedData["alert2ObsScene"]
	if("alert2ObsSourceGroup" in parsedData):
		alertObsSourceGroup[2] = parsedData["alert2ObsSourceGroup"]
	if("alert2TextMessage" in parsedData):
		alertTextMessage[2] = parsedData["alert2TextMessage"]
	if("alert2Delay" in parsedData):
		alertDelay[2] = int(parsedData["alert2Delay"])
	if("alert2Desc" in parsedData):
		alertDesc[2] = parsedData["alert2Desc"]
	if("alert2Display" in parsedData):
		alertDisplayString = parsedData["alert2Display"]
		if (alertDisplayString == ""):
			alertDisplay[2] = 10
		else:
			alertDisplay[2] = int(alertDisplayString) 
		#end if
	    
	# Alert 3
	if("alert3ObsScene" in parsedData):
		alertObsScene[3] = parsedData["alert3ObsScene"]
	if("alert3ObsSourceGroup" in parsedData):
		alertObsSourceGroup[3] = parsedData["alert3ObsSourceGroup"]
	if("alert3TextMessage" in parsedData):
		alertTextMessage[3] = parsedData["alert3TextMessage"]
	if("alert3Delay" in parsedData):
		alertDelay[3] = int(parsedData["alert3Delay"])
	if("alert3Desc" in parsedData):
		alertDesc[3] = parsedData["alert3Desc"]
	if("alert3Display" in parsedData):
		alertDisplayString = parsedData["alert3Display"]
		if (alertDisplayString == ""):
			alertDisplay[3] = 10
		else:
			alertDisplay[3] = int(alertDisplayString) 
		#end if
		
	# Alert 4
	if("alert4ObsScene" in parsedData):
		alertObsScene[4] = parsedData["alert4ObsScene"]
	if("alert4ObsSourceGroup" in parsedData):
		alertObsSourceGroup[4] = parsedData["alert4ObsSourceGroup"]
	if("alert4TextMessage" in parsedData):
		alertTextMessage[4] = parsedData["alert4TextMessage"]
	if("alert4Delay" in parsedData):
		alertDelay[4] = int(parsedData["alert4Delay"])
	if("alert4Desc" in parsedData):
		alertDesc[4] = parsedData["alert4Desc"]
	if("alert4Display" in parsedData):
		alertDisplayString = parsedData["alert4Display"]
		if (alertDisplayString == ""):
			alertDisplay[4] = 10
		else:
			alertDisplay[4] = int(alertDisplayString) 
		#end if
	
	# Alert 5
	if("alert5ObsScene" in parsedData):
		alertObsScene[5] = parsedData["alert5ObsScene"]
	if("alert5ObsSourceGroup" in parsedData):
		alertObsSourceGroup[5] = parsedData["alert5ObsSourceGroup"]
	if("alert5TextMessage" in parsedData):
		alertTextMessage[5] = parsedData["alert5TextMessage"]
	if("alert5Delay" in parsedData):
		alertDelay[5] = int(parsedData["alert5Delay"])
	if("alert5Desc" in parsedData):
		alertDesc[5] = parsedData["alert5Desc"]
	if("alert5Display" in parsedData):
		alertDisplayString = parsedData["alert5Display"]
		if (alertDisplayString == ""):
			alertDisplay[5] = 10
		else:
			alertDisplay[5] = int(alertDisplayString) 
		#end if
		
	Parent.Log(ScriptName, "Reloading finished")
	return
