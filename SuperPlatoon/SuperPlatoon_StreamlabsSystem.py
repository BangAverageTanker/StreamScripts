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
ScriptName = "!supatoon"
Website = "https://www.dimensionv.de"
Description = "Initiates a countdown on chat for super platoon using the %s command" % (ScriptName)
Creator = "Slimez40k/Karubian"
Version = "3.1.0"

#---------------------------------------
# Set Variables
#---------------------------------------
command = ScriptName
HELP = "help"
JOININ = "join"
commandPermission = "Moderator"
commandInfo = "Initiates a countdown for super platooning in World of Tanks"

launchText = "CLICK!"
countDownTime = 5
server = 'USC'
showTier = 0

useSubMode = True

effectiveLaunchText = launchText
effectiveTime = countDownTime
effectiveServer = server
effectiveShowTier = showTier

coolDownTime = countDownTime * 5

useBoth = True
isFromTwitch = True
isFromDiscord = True
isFromMixer = True
isFromYoutube = True

showHelpAndQuit = False
showJoinAndQuit = False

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
    global isFromMixer
    global isFromYoutube
    global coolDownTime
    global showHelpAndQuit
    global showJoinAndQuit
    
    if (data.IsChatMessage()):
        if (checkPermissionToRun(data)):
            if(not useBoth):
                isFromTwitch = data.IsFromTwitch()
                isFromDiscord = data.IsFromDiscord()
                isFromMixer = data.IsFromMixer()
                isFromYoutube = data.IsFromYoutube()
            else:
                isFromTwitch = useBoth
                isFromDiscord = useBoth
                isFromYoutube = useBoth
                isFromMixer = useBoth
            parseParameters(data)
            if(showHelpAndQuit):
                showHelp()
            elif(showJoinAndQuit):
                showHowToJoin()
            else:
                Parent.AddCooldown(ScriptName, command, coolDownTime)
                runCountDown(effectiveTime, effectiveServer, effectiveShowTier)
    # Removed as seems to be a bug.
    #    else:
    #        if (Parent.IsOnCooldown(ScriptName, command)):
    #            sendMessage("%s: on cooldown" % (command))

    return
 
#---------------------------------------
# [Required] Tick Function
#---------------------------------------
def Tick():
    return
    
#---------------------------------------
# Load the settings from JSON
#---------------------------------------
def ReloadSettings(jsonData):
    global launchText
    global useSubMode
    global useBoth
    global countDownTime
    global server
    global coolDownTime
    global showTier
    global showHelpAndQuit
    global showJoinAndQuit

    showHelpAndQuit= False ;
    Parent.Log(ScriptName, "Reloading settings")

    parsedData = json.loads(jsonData)

    if("launchText" in parsedData):
      launchText = parsedData["launchText"]
    if("useSubMode" in parsedData):
      useSubMode = parsedData["useSubMode"]
    if("useBoth" in parsedData):
      useBoth = parsedData["useBoth"]
    if("countDownTime" in parsedData):
      countDownTime = int(parsedData["countDownTime"])
    if("server" in parsedData):
      server = parsedData["server"]
    if("showTier" in parsedData):
      showTier = parsedData["showTier"]
  
    coolDownTime = (countDownTime+4) * 2

    Parent.Log(ScriptName, "Reloading finished")
    return

def parseParameters(data):
    global effectiveTime
    global effectiveServer
    global showHelpAndQuit
    global showJoinAndQuit
    global effectiveShowTier
    global HELP
    global JOININ

    paramCount = data.GetParamCount()

    effectiveTime = countDownTime
    effectiveServer = server
    effectiveShowTier = showTier
    showHelpAndQuit = False
    showJoinAndQuit = False

    if(paramCount == 2):
        if(data.GetParam(1) == HELP):
            showHelpAndQuit = True
            return
        elif (data.GetParam(1) == JOININ):
            showJoinAndQuit = True 
            return 
        effectiveTime = int(data.GetParam(1))
        effectiveShowTier = showTier
        effectiveServer = server
    elif(paramCount == 3):
        effectiveTime = int(data.GetParam(1))
        effectiveShowTier = int(data.GetParam(2))
        effectiveServer = server
    elif(paramCount == 4):
        effectiveTime = int(data.GetParam(1))
        effectiveShowTier = int(data.GetParam(2))
        effectiveServer = data.GetParam(3)
        
    return

def checkPermissionToRun(data):
    result = data.GetParam(0).lower() == command
    result = result and not Parent.IsOnCooldown(ScriptName, command)
    result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
    return result

def runCountDown(count, server, showTier):
    if(useSubMode and isFromTwitch):
        Parent.SendTwitchMessage("/subscribers")
        
    sendMessage("Initiating %s on the following server: %s" % (ScriptName, server) )

    if(showTier > 0):
        sendMessage("for the following tier: %d" % (showTier))
    
    sendMessage("%s starts in:" % (ScriptName)) 

    for step in range(count, 0, -1):
        sendMessage("  %d" % (step))

    sendMessage("%s" % (launchText))
        
    if(useSubMode and isFromTwitch):
       Parent.SendTwitchMessage("/subscribersoff")
    
    return

def showHelp():
    sendMessage("%s [<tier>|<tier> <countDownTime>|<tier> <countDownTime> <regions>]" % (command) )
    sendMessage("tier: Tier to choose for super platoons (0 is do not display!)")
    sendMessage("countDownTime: time for the countdown in seconds")
    sendMessage("regions: selected server. Can be any ONE of EU1, EU2, EU3, USC or LATAM")
    sendMessage("         Use one of the following syntax: EU1, EU2, EU3, USC or LATAM")
    return

    
def showHowToJoin():
    sendMessage("To join in with %s you need to do the following: " % (command) )
    sendMessage("1) Be on the same server!")
    sendMessage("2) in Settings > General Tab > Random Battle Types please only have Standard Battles checked - like this:")
    sendMessage("[x] Standard Battles")
    sendMessage("[ ] Encounter battles (after researching Tier IV vehicles)")
    sendMessage("[ ] Assault (after researching Tier VI vehicles)")
    sendMessage("[ ] Grand Battle (for vehicles of certain tiers)")
    sendMessage("") 
    sendMessage("3) In chat you will some blurb - then a countdown like this:")
    sendMessage("3") 
    sendMessage("2") 
    sendMessage("1") 
    sendMessage("4) After this you will see this message:") 
    sendMessage("%s" % (launchText) )
    sendMessage("5) At this point you should click the battle button and you will have a chance of getting into the same battle.") 
    sendMessage("Good Luck!") 
    return

def sendMessage(message):
    
    if(isFromTwitch or isFromYoutube or isFromMixer):
        Parent.SendStreamMessage(message)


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
 
def startCountDown():
    global launchText
    global useSubMode
    global useBoth
    global isFromTwitch
    global countDownTime
    global server
    global coolDownTime
    global showTier
    
    useBoth=False
    isFromTwitch=True

    if (not Parent.IsOnCooldown(ScriptName, command)):
        Parent.AddCooldown(ScriptName, command, coolDownTime)
        runCountDown(countDownTime, server, showTier)
    #else:
    #    sendMessage("%s: on cooldown" % (command))
        
    return

def viewReadmeTxt():
    ReadMeFile = os.path.join(os.path.dirname(__file__),"README.txt")
    os.startfile(ReadMeFile)
    return
    
def viewReleaseNotes():
    global Version
    ReadMeFile = os.path.join(os.path.dirname(__file__),"ReleaseNotes"+Version+".docx")
    os.startfile(ReadMeFile)
    return