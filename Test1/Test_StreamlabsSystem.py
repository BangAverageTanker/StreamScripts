#------------------------------------------------------------------------------
# Import Libraries
#------------------------------------------------------------------------------
import sys
import os
import codecs
import clr
import time
import json
import datetime
import re
import random
import urllib

#sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
#------------------------------------------------------------------------------
# Script Information
#------------------------------------------------------------------------------
ScriptName = "Script Test Bed"
Website = ""
Description = "Various Scripts in Test mode"
Creator = "Slimez40k/BangAverageTanker"
#------------------------------------------------------------------------------
# Version History
# 1.0.0 - Initial version
# 1.0.1 - Add ZDB Pure number guesser
# 1.0.2 - Add "profanity" warning
# 1.1.0 - Add extra "profanities"
#         Add !beer Command 
# 1.1.1 - Updated "profanities" file structure
# 1.2.0 - Add "!start" command
# 1.2.1 - Extra logic to catch "drakaard" attempts to avoid the VMS
# 1.3.0 - Add Session stats refresh timer. Removed some profanities.
# 1.3.1 - Bit Girls Promo
# 1.3.2 - Add "!begin" Command 
# 1.3.3 - Added BitToberFest Girls
# 1.4.0 - Added "!drink" command 
# 1.5.0 - Latest XXX Timers
#       - Added 4rty to VMS
# 1.6.0 - Twitch Auththentication.
# 2.0.0 - Fixes / Rewrite.
#------------------------------------------------------------------------------
Version = "2.0.0b3"

#------------------------------------------------------------------------------
# Set Variables
#------------------------------------------------------------------------------
command = "!test"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Test Bed script for various commands"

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
globalZBGRunning = False;

doInit =  True
iterations = 1

#------------------------------------------------------------------------------
# Version 2 Variables
#------------------------------------------------------------------------------
alertDisplayed = False
closeAlertTime = time.localtime()
alertObsScene = ["","","","","",""]
alertObsSourceGroup = ["","","","","",""]
alertTextMessage = ["","","","","",""]
alertDesc = ["","","","","",""]
alertDelay = [0,0,0,0,0,0]
alertDisplay = [0,0,0,0,0,0]
#------------------------------------------------------------------------------
# Default Profanity list
#------------------------------------------------------------------------------
profanities = ["zoe", "zoeballz", "ballz", 
               "artillery", "arty", "spg", "arta", "arti", "rt", "r t", "r tee", "arr tee", "4rt",
               "marybanks", "mary banks", "marywanks", "mary wanks",
               "boss", "quimm",
               "ebr", "wheelie"
               ]
offenders = []
profanityOccurance = []

#------------------------------------------------------------------------------
# !beer variables
#------------------------------------------------------------------------------
beercount = 0

#------------------------------------------------------------------------------
# Stream Start
#------------------------------------------------------------------------------
startingStream = False
startTime = time.localtime()
switchTime = 300
switchScene = ""
micAudioSource = ""
micVideoSource = ""
mainScene = ""
introSource = ""
introShown = False
#------------------------------------------------------------------------------
# Session Stats Refresher.
#------------------------------------------------------------------------------
sessionStatsLastTime = time.localtime()
sessionStatsRefreshTime = 0
sessionStatsRefreshSource = ""
sessionStatsContainerSource =  ""
sessionStatsHiding = False
showSessionStats = False
#------------------------------------------------------------------------------
# Useful "Scenes"
#------------------------------------------------------------------------------
myWoTScene = "2 WOT Stream"
#------------------------------------------------------------------------------
# Bit Girls Promo
#------------------------------------------------------------------------------
bitGirlsPromoSource = ""
bitGirlsPromoSourceShowing = False
bitGirlsPromoSourceShowTime = time.localtime()
#------------------------------------------------------------------------------
# !beer / !drink Commands 
#------------------------------------------------------------------------------
beerUser = ""
beerShown = False
beerShowTime = time.localtime()
beerGirlSource = ""
drinkUser = ""
drinkShown = False
drinkShowTime = time.localtime()
drinkGirlSource = ""
#------------------------------------------------------------------------------
# Latest XXXX Timers
#------------------------------------------------------------------------------
latestShowTime = time.localtime()
latestRefreshTime = time.localtime()
latestRefreshSleepDelay = 270
latestRefreshDisplayDelay = 30
latestType = "Cheer" 
# Can be
# Cheer (default)
# Follow
# Sub
latestShown=False
CLIENT_ID = ""
ACCESS_TOKEN = ""
BROADCASTER_ID = ""
REFRESH_TOKEN = ""
EXPIRES_IN = ""
# ==========================
# Extra Twitch Auth CONFIG
# ==========================
REDIRECT_URI = "http://localhost:8080"
SCOPES = [
    "moderator:manage:shoutouts",
    "moderator:read:followers",
    "bits:read",
    "channel:read:subscriptions"
]
lastAuthTokenRefresh= time.localtime()
# ==========================
# Settings file 
# ==========================
SETTINGS_FILE = os.path.join(os.path.dirname(__file__), "settings.json")
settings = None;
# ==========================
# Tick Check Timer
# ==========================
LastTickCheck=time.localtime();
#------------------------------------------------------------------------------
# End of variables.
#------------------------------------------------------------------------------

random.seed()    
#------------------------------------------------------------------------------
# Intialize Data (Only called on Load)
#------------------------------------------------------------------------------
def Init():
    # loadSettingsFile(__file__, filename='settings.json')
    ReloadSettings();
    return
 
#------------------------------------------------------------------------------
# Execute Data / Process Messages
#------------------------------------------------------------------------------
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
				doTestCommand(data)
	#else:
	#	doTestCommand(data)
	#else:
	#	if (tickMessage):
	#			
	#	else:
	#		Parent.SendTwitchMessage(command+":Execute:"+data)
	return
 
#------------------------------------------------------------------------------
# [Required] Tick Function
#------------------------------------------------------------------------------
def Tick():
    ##ReloadSettings();
    global LastTickCheck ;
    # only check tick Commands every 30 seconds
    tNow = time.mktime(time.localtime())
    lastTimeInSecs = time.mktime(LastTickCheck)
    if ((tNow - lastTimeInSecs) > 10) :
        LastTickCheck = time.localtime() 
        doSceneSwitch();
        doSessionStatsRefresh();
        doShowLatest();
        doEnsureValidToken();
        doHideSources ();
    return
				
def parseParameters(data):
    return

# -----------------------------------------
# Settings
# -----------------------------------------
def LoadSettings():
    global SETTINGS_FILE
    #Log(ScriptName, "LoadSettings() filename:"+SETTINGS_FILE)
    try:
        with codecs.open(SETTINGS_FILE, encoding='utf-8-sig') as jsonData:
            return json.load(jsonData)

    except Exception as ex:
        Parent.Log(ScriptName, "LoadSettings:"+str(ex))

    return None

def SaveSettings(settings):
    global SETTINGS_FILE
    
    try:
        with open(SETTINGS_FILE, "w") as f:
            json.dump(settings, f, indent=4)

    except Exception as ex:
        Parent.Log(ScriptName, "SaveSettings:"+str(ex))
	
def checkPermissionToRun(data):
	global command
	global commandPermission
	global commandInfo
	
	## result = data.GetParam(0).lower() == command
	## result = result and not Parent.IsOnCooldown(ScriptName, command)
	## result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
	##return result
	return True
	
def showHelp():
    return

def sendMessage(message):
    if(isFromTwitch):
        Parent.SendTwitchMessage(message)

    if(isFromDiscord):
        Parent.SendDiscordMessage(message)

    Log(ScriptName, message)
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
#------------------------------------------------------------------
#   [Optional] ScriptToggled (Notifies you when a user disables your script or enables it)
#------------------------------------------------------------------
def ScriptToggled(state):
	global tickMessage
	tickMessage=state
	return
    
def is_number(s):
    try:
        int(s)
        return True
    except ValueError:
        return False
	
def doTestCommand(data):
    global globalZBGRunning ;
    
    if (data.IsChatMessage()):
        isZBGRunning(data);
        #Parent.SendTwitchMessage("MSG RCVD: ["+data.Message+"]");
        #Log(ScriptName, "%s: [%s]" % (data.User, data.Message));
        #Parent.SendTwitchMessage("Command: ["+data.GetParam(0).lower()+"]");
        if (data.GetParam(0).lower() == "!ticket"):
            command="wsl trans --no-translate -speak '"+data.User+" please dont use the \!ticket command. You will only get banned by another rogue mod!'";
            #Parent.Log(ScriptName, "command:"+command);
            #stream = os.popen(command)
        else:
            # New ZBG Processing
            if (globalZBGRunning == True):
                sGuess=data.GetParam(0) ;
                if (is_number(sGuess) == True):
                    guess=int(sGuess) ;
                    if (guess >= 0):
                        if (guess <= 30):
                            Log(ScriptName, "ZBG Guess[%s: %s]" % (data.User, guess));
                            doZBGGuess(guess, data.User)
                        #End If        
                    #End If
                #End If
            #End If
        #End If
        checkForProfanity(data) ;
        if (data.GetParam(0).lower() == "!drink"):
            doDrinkCommand(data)
        if (data.GetParam(0).lower() == "!beer"):
            doBeerCommand(data)
        if (data.GetParam(0).lower() == "!start"):
            startStream(data)
        if (data.GetParam(0).lower() == "!begin"):
            doBeginSwitch(data)
        if (data.GetParam(0).lower() == "!bitgirls"):
            bitGirlsPromo(data)   
        Log(ScriptName, "%s: [%s]" % (data.User, data.Message));
    #else:
    #    Log(ScriptName, "[%s]" % (data.RawData));
    #End If
    return

def doShowScene2(obsSourceGroup, obsScene):
	
	Parent.SetOBSSourceRender(obsSourceGroup, True, obsScene, callback)	
	return
	
def doHideScene2(obsSourceGroup, obsScene):
	
	Parent.SetOBSSourceRender(obsSourceGroup, False, obsScene, callback)
	return

def Log(ScriptName, message):
    logfile = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"chat_"+datetime.datetime.now().strftime("%Y%m%d")+".log") ;
    f=open(logfile, "a")
    f.write("[%s] - %s \n" % (datetime.datetime.now().strftime("%Y%m%d %H:%M:%S"), message)) ;
    f.close();
    ##Parent.Log(ScriptName, "[%s] - %s" % (datetime.datetime.now().strftime("%Y%m%d %H:%M:%S"), message)) ;
    return
      
#---------------------------------------
# Modified Zero Damage Bingo Guess
#---------------------------------------
   
def doZBGGuess(guess, user):
    sGuess = str(guess) ;
    command = os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"zdbg.bat")+" "+ user +" "+sGuess
    #Parent.Log(ScriptName, "command:"+command)
    stream = os.popen(command)
    output = stream.read()
    message = output.strip()
    message = output.strip()
    sendMessage(message)
    return

def isZBGRunning(data):
    global globalZBGRunning ;
    runningFile=r"C:\Users\the_s\AppData\Local\Temp\zdb_runfile" ;
    globalZBGRunning = os.path.isfile(runningFile);
    return
    
def checkForProfanity(data):
    global profanities
    global offenders
    profanityFound=False
    for profanity in profanities:
        if (data.Message.lower().find(profanity) >= 0):
            ## Single word
            if (data.Message.lower() == profanity):
                profanityFound=True
                Log(ScriptName, "Single Word match:"+profanity)
                break
            ## 
            if (re.search("\A"+profanity+"[ ,.:!?'-]",data.Message.lower() ) != None):
                profanityFound=True
                Log(ScriptName, "1st Word match:"+profanity)
                break   
            ##if (re.search("\A"+profanity+"[a-z]",data.Message.lower() ) != None):
            ##    profanityFound=True
            ##    break
            ## last Word
            if (re.search("[ ,.:~'\"]"+profanity+"\Z",data.Message.lower() ) != None):
                profanityFound=True
                Log(ScriptName, "Last Word #1 match:"+profanity)
                break
            ## last Word 2
            if (re.search("[ ,.:~'\"]"+profanity+"['\".!?~]",data.Message.lower() ) != None):
                profanityFound=True
                Log(ScriptName, "Last Word #2 match:"+profanity)
                break
            ## Mid sentence
            if (re.search("[ ,.:~'\"]"+profanity+"['\".!?~ ]",data.Message.lower() ) != None):
                profanityFound=True
                Log(ScriptName, "Mid sentence match:"+profanity)
                break          
            ## full Word
            if (data.Message.lower().find(" "+profanity+"[ ,.:!?'\- ]") >= 0):
                profanityFound=True
                Log(ScriptName, "Full Word match:"+profanity)
                break 
            ## quoted word
            if (data.Message.lower().find("[~\"']"+profanity+"[~\"']") >= 0):
                profanityFound=True
                Log(ScriptName, "Quoted Word match:"+profanity)
                break
        
        ##if (profanity.find(" ") == 0):
        if True:
            if profanityFound != True: 
                # ".-" last
                proRegex = "((-)+|( )+|(_)+)"     
                #Log(ScriptName, "Check for \" Drakaard cheats \"")
                ## Drakaard cheats!
                ## initial Cheat - just add spaces to the "word"
                ##  ie "arty"  becomes "a r t y" 
                ## Build match string
                drakaardProfanity="((\A)|( ))"
                i=1
                for c in list(profanity):
                    drakaardProfanity=drakaardProfanity+c
                    if (i < len(profanity)):
                        drakaardProfanity=drakaardProfanity+proRegex
                    #End if
                    i=i+1
                #End For
                #Log(ScriptName, "drakaardProfanity["+drakaardProfanity+"]")
                if (re.search(drakaardProfanity, data.Message.lower() ) != None):
                    profanityFound=True
                    #sendMessage("Drakaard cheat 1 found")
                    break
                ## Modified Cheat - add a random space to the "word"
                ##  ie "arty"  becomes "art y" or "a rty" or "ar ty"
                ## Build match string
                #Log(ScriptName, "Check for \" Drakaard cheat 2 \"")
                i=1
                while i < len(profanity):   
                    drakaardProfanity="((\A)|( ))"
                    j=1    
                    for c in list(profanity):
                        drakaardProfanity=drakaardProfanity+c
                        if (i==j):
                            drakaardProfanity=drakaardProfanity+proRegex
                        j=j+1
                    #End For
                    #Log(ScriptName, "drakaardProfanity "+str(i)+"["+drakaardProfanity+"]")
                    i=i+1
                    if (re.search(drakaardProfanity, data.Message.lower() ) != None):
                        profanityFound=True
                        #Log(ScriptName, "Drakaard cheat 2 found- position:"+str(i))
                        break                
                #End while
            #End if
        #End if
    #End For
    if profanityFound == True:
        offenders.append(data.User);
        namePath= buildNamePath(data.User.lower());
        if os.path.exists(namePath) == False:
            os.mkdir(namePath);
        nameSound=os.path.join(namePath, data.User+".mp3")
        if os.path.exists(nameSound) == False:
            #file does not exists so create it!
            command = os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"sayuser.bat")+" "+ data.User+".mp3 " + data.User.lower()
            #Parent.Log(ScriptName, "command:"+command);
            output = os.system(command);
            #Parent.Log(ScriptName, "output:"+str(output));
        fineSound="fine1-fast.mp3"
        fineLevel="1"
        fineText=", you are fined 1 credit for a violation of the verbal morality statute."
        if (offenders.count(data.User) > 5):
            fineSound="fine5-fast.mp3"
            fineLevel="2"
            fineText=", you are fined 5 credits for a violation of the verbal morality statute."
        if (offenders.count(data.User) > 2):
            if ((offenders.count(data.User) % 2) == 1):
                fineSound="RepeatedViolation-Fast.mp3"
                fineLevel="3"
                fineText=", your repeated violation of the verbal morality statute has caused me to inform the fun police. Please remain where you are for your reprimand."
        fileName="fine-"+fineLevel+"-"+data.User+".mp3"
        Log(ScriptName, "fileName [%s]" % (fileName));
        file2play=os.path.join(namePath, fileName);
        Log(ScriptName, "file2play [%s]" % (file2play));
        if os.path.exists(file2play) == False:
            Log(ScriptName, "file2play [%s]" % (file2play));
            command=os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"bin"),"profanity2.bat")
            Log(ScriptName, "command [%s]" % (command+" "+data.User+".mp3 "+fineSound+" "+fileName+" "+data.User.lower()));
            stream=os.popen(command+" "+data.User+".mp3 "+fineSound+" "+fileName+" "+data.User.lower())
            output = stream.read()
            Log(ScriptName, "output [%s]" % (output));
        if os.path.exists(file2play) == True:
            result = Parent.PlaySound(file2play,1.0)
        sendMessage(data.User+fineText)
    return

def buildNamePath(user):
    namePath=os.path.join(os.path.join(os.path.join(os.path.join(os.path.dirname(__file__), "collateral"),"Audio"),"Users"),user);
    return namePath

def doBeerCommand(data):
    global command
    global commandPermission
    global commandInfo
    global beercount
    global beerUser
    global beerShown
    global beerShowTime 
    global beerGirlSource
	
    # result = result and not Parent.IsOnCooldown(ScriptName, command)
    #if (Parent.HasPermission(data.User, "Broadcaster", commandInfo) == True):
    beerUser=data.User.lower() ;
    if (data.User.lower() == "bangaveragetanker"):
        # Reset Beer count
        if (data.GetParam(1).lower() == 'reset'):
            beercount = 0
            Parent.SetOBSSourceRender("Beerometer1", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer2", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer3", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer4", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer5", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer6", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer7", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer8", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer9", False, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("Beerometer10", False, "SS_Beerometer", callback)
        else:
            beercount = beercount + 1
            girl=random.randrange(1, 8) 
            Log(ScriptName, "Girl chosen "+str(girl));
            Parent.SetOBSSourceRender("Beerometer"+str(beercount), True, "SS_Beerometer", callback)
            Parent.SetOBSSourceRender("BitToberFestGirl#"+str(girl), True, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("TonightsDrinks", True, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("BitToberFest", True, "2 WOT Stream", callback)
            ## Hidden in doHideSources()
            beerShown = True
            beerShowTime = time.localtime();
            beerGirlSource = "BitToberFestGirl#"+str(girl);
            sendMessage("Cheers!")
        # endif
    else:
        Parent.SetOBSSourceRender("TonightsDrinks", True, "2 WOT Stream", callback)
        beerShown = True
        beerShowTime = time.localtime();
        beerGirlSource = "BitToberFestGirl#"+str(girl);
        sendMessage("*hic*")
    return

def doDrinkCommand(data):
    global command
    global commandPermission
    global commandInfo
    global beercount
    global drinkUser
    global drinkShown
    global drinkShowTime 
    global drinkGirlSource
	
    # result = result and not Parent.IsOnCooldown(ScriptName, command)
    #if (Parent.HasPermission(data.User, "Broadcaster", commandInfo) == True):
    drinkUser=data.User.lower() ;
    if (data.User.lower() == "bangaveragetanker"):
        # Reset drink count
        if (data.GetParam(1).lower() == 'reset'):
            beercount = 0
            Parent.SetOBSSourceRender("Coffee#1", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#2", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#3", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#4", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#5", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#6", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#7", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#8", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#9", False, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("Coffee#10", False, "2 WOT Stream", callback)
        else:
            beercount = beercount + 1
            girl=random.randrange(1, 10) 
            Log(ScriptName, "Girl chosen "+str(girl));
            Parent.SetOBSSourceRender("Coffee#"+str(beercount), True, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("TonightsDrinks", True, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("BitToberFestGirl#"+str(girl), True, "2 WOT Stream", callback)
            Parent.SetOBSSourceRender("BitToberFest", True, "2 WOT Stream", callback)
            ## Hidden in doHideSources()
            drinkShown = True
            drinkShowTime = time.localtime();
            drinkGirlSource = "BitToberFestGirl#"+str(girl);
            sendMessage("mmmmm drink!") ;
        # endif
    else:
        Parent.SetOBSSourceRender("TonightsDrinks", True, "2 WOT Stream", callback)
        girl=random.randrange(1, 10) 
        drinkShown = True
        drinkShowTime = time.localtime();
        drinkGirlSource = "BitToberFestGirl#"+str(girl);
    return

def bitGirlsPromo(data):
    global bitGirlsPromoSource
    global bitGirlsPromoSourceShowing
    global bitGirlsPromoSourceShowTime
    global myWoTScene
    #Log(ScriptName, "bitGirlsPromo() bitGirlsPromoSourceShowing:"+str(bitGirlsPromoSourceShowing)) ; 
    #Log(ScriptName, "bitGirlsPromo() bitGirlsPromoSource:"+str(bitGirlsPromoSource)) ;
    if (bitGirlsPromoSourceShowing == False ):
        Parent.SetOBSSourceRender(bitGirlsPromoSource, True, myWoTScene, callback)
        ## Parent.SetOBSSourceRender(bitGirlsPromoSource, False, myWoTScene, callback)
        ## Hidden in doHideSources()
        bitGirlsPromoSourceShowing = True ;
        bitGirlsPromoSourceShowTime = time.localtime();
        #Log(ScriptName, "bitGirlsPromo() bitGirlsPromoSourceShowing:"+str(bitGirlsPromoSourceShowing)) ; 
        #Log(ScriptName, "bitGirlsPromo() bitGirlsPromoSourceShowTime:"+str(bitGirlsPromoSourceShowTime)) ; 
    return

def doHideSources ():
    global bitGirlsPromoSource
    global bitGirlsPromoSourceShowing
    global bitGirlsPromoSourceShowTime
    global myWoTScene
    
    global beerUser
    global beerShown
    global beerShowTime 
    global beerGirlSource
	
    global drinkUser
    global drinkShown
    global drinkShowTime 
    global drinkGirlSource
	
    global introShown
    global introShowTime
    global introSource
    global mainScene
    global startMessage
    
    
    if (bitGirlsPromoSourceShowing == True):
        tNow = time.localtime()
        showTimeInSecs = time.mktime(bitGirlsPromoSourceShowTime)
        nowInSecs = time.mktime(tNow)
        #Log(ScriptName, "doHideSources() "+str(nowInSecs - showTimeInSecs));
        if ((nowInSecs - showTimeInSecs) > 5):
            Parent.SetOBSSourceRender(bitGirlsPromoSource, False, myWoTScene, callback) ;
            bitGirlsPromoSourceShowing = False ;
        #Endif      
    #Endif
    
    if (beerShown == True) :
        #Log(ScriptName, "doHideSources() beerShown:"+str(beerShown));
        tNow = time.localtime()
        showTimeInSecs = time.mktime(beerShowTime) 
        nowInSecs = time.mktime(tNow)
        if ((nowInSecs - showTimeInSecs) > 8):
            #Log(ScriptName, "doHideSources() beerShown:"+str(beerShown));
            if (beerUser == "bangaveragetanker"):
                Parent.SetOBSSourceRender("TonightsDrinks", False, myWoTScene, callback)
                Parent.SetOBSSourceRender("BitToberFest", False, myWoTScene, callback)
                Parent.SetOBSSourceRender(beerGirlSource, False, myWoTScene, callback)           
            else :
                Parent.SetOBSSourceRender("TonightsDrinks", False, myWoTScene, callback)
            #EndIf
            beerShown = False 
        #EndIf
    #Endif

    if (drinkShown == True) :
        tNow = time.localtime()
        showTimeInSecs = time.mktime(drinkShowTime) 
        nowInSecs = time.mktime(tNow)
        if ((nowInSecs - showTimeInSecs) > 10):
            if (drinkUser == "bangaveragetanker"):
                Parent.SetOBSSourceRender("TonightsDrinks", False, myWoTScene, callback)
                Parent.SetOBSSourceRender("BitToberFest", False, myWoTScene, callback)
                Parent.SetOBSSourceRender(drinkGirlSource, False, myWoTScene, callback)           
            else :
                Parent.SetOBSSourceRender("TonightsDrinks", False, myWoTScene, callback)
            #EndIf
            drinkShown = False 
        #EndIf
    #Endif
    
    
    ## Itro Scene Switch step 6
    ##time.sleep(18)
    # 6) Hide "introSource" / my StandByForAction    
    if (introShown == True):
        tNow = time.localtime()
        showTimeInSecs = time.mktime(introShowTime) 
        nowInSecs = time.mktime(tNow)
        if ((nowInSecs - showTimeInSecs) > 18):
            Parent.SetOBSSourceRender(introSource, False, mainScene, callback)   
            sendMessage(startMessage)
            startingStream = False
            introShown = False
        #EndIf
    #Endif
    
    return
    
def initProfanityCount ():
    global profanities
    global profanityOccurance
    
    for profanity in profanities:
        print(profanity)
        profanityOccurance.append(
            {
            "profanity": profanity,
            "count": 0
            } )
    #End For   
    return


def updateProfanityCount ( profanitytoupdate ):
	global profanities
	global profanityOccurance
    
	print("profanity to update:"+profanitytoupdate)
	index=0
	for profanity in profanities:
		print("checking:"+profanity)
		if (profanitytoupdate == profanityOccurance[index].get("profanity")):
			print("match")
			count = profanityOccurance[index].get("count")+1
			print("count:"+str(count))
			profanityOccurance[index]["count"]=count
			break
		index=index+1
	#End For   
	return
    
def startStream (data):
    global startingStream
    global startTime
    global switchTime
    global switchScene
    global micAudioSource
    global micVideoSource
    global settings
    global mainScene
    
    switchTime = settings["stream_start_switch_time"]         ## "300"
    mainScene = settings["stream_start_main_scene"]           ## "2 WOT Stream"
    startScene = settings["stream_start_initial_scene"]       ## "0 WOT Stream Start 3"
    switchScene = settings["stream_start_switch_scene"]       ## "0 WOT Stream Start 3.1"
    micAudioSource = settings["stream_start_mic_to_mute"]     ## "#3 Mic/Aux"
    micVideoSource = settings["stream_start_mic_mute_source"] ## "Mic Muted"
    introSource = settings["stream_start_intro_source"]       ## "StandbyForAction"
    
    if (data.User.lower() == "bangaveragetanker"):
        if (Parent.IsLive() == False) :
            # Scene mainScene
            # 1) mute mic Audio
            if (micAudioSource != "") :
                Parent.SetOBSMute(micAudioSource,True,callback)
            # 2) Display Audio Muted Icon
            if (micVideoSource != "") :
                Parent.SetOBSSourceRender(micVideoSource, True, mainScene, callback)
            # 3) Show "introSource" / my STandByForAction
            if (introSource != "") :
                Parent.SetOBSSourceRender(introSource, True, mainScene, callback)
            # 4) Switch to initial Starting Scene
            Parent.SetOBSCurrentScene(startScene, callback)
            startTime=time.localtime();
            # 6) mute mic Audio
            if (micAudioSource != "") :
                Parent.SetOBSMute(micAudioSource,True,callback)
            # 8) Display Audio Muted Icon
            if (micVideoSource != "") :
                Parent.SetOBSSourceRender(micVideoSource, True, mainScene, callback)
            
            sendMessage("Stream is starting in: "+str(switchTime/60))
            startingStream = True ;
           
    return
    
def doSceneSwitch ( ):
    global startingStream
    global startTime
    global switchTime
    global switchScene
    # Check if stream is starting
    if (startingStream == True ):
        tNow = time.localtime()
        startTimeInSecs = time.mktime(startTime)
        nowInSecs = time.mktime(tNow)
        if ((nowInSecs - startTimeInSecs) > switchTime):
        # ok Switch to 2nd Scene 
            Parent.SetOBSCurrentScene(switchScene, callback)
            startingStream = False
            sendMessage("Stream is starting shortly...")
    return 

def doBeginSwitch (data):
    global startingStream
    global startTime
    global switchTime
    global switchScene
    global startingStream
    global startTime
    global switchTime
    global switchScene
    global micAudioSource
    global micVideoSource
    global mainScene
    global settings
    global introShown
    global introShowTime
    global introSource
    global startMessage
    
    ##mainScene = "2 WOT Stream"
    ##micAudioSource = "#3 Mic/Aux"
    ##micVideoSource = "Mic Muted"
    ##introSource = "StandbyForAction"
    introSource = settings["stream_start_intro_source"]       ## "StandbyForAction"
    
    # if ((nowInSecs - startTimeInSecs) > switchTime):
    if (data.User.lower() == "bangaveragetanker"):
        # Scene mainScene
        # 1) unmute mic Audio
        if (micAudioSource != "") :
            Parent.SetOBSMute(micAudioSource,False,callback)
        # 2) Hide Audio Muted Icon
        if (micVideoSource != "") :
            Parent.SetOBSSourceRender(micVideoSource, False, mainScene, callback)
        # 3) Switch back to Scene
        Parent.SetOBSCurrentScene(mainScene, callback)
        # 4) Unmute mic Audio
        if (micAudioSource != "") :
            Parent.SetOBSMute(micAudioSource, False,callback)
        # 5) Hide Audio Muted Icon
        if (micVideoSource != "") :
            Parent.SetOBSSourceRender(micVideoSource, False, mainScene, callback)
        # Wait until video plays.
        ## Hidden in doHideSources()            
        startMessage=data.User+" is go!!"
        if (introSource != "") :
            introShown = True
            introShowTime = time.localtime() ;
            
    
    return 

def doSessionStatsRefresh ( ):
    global sessionStatsLastTime
    global sessionStatsRefreshTime
    global sessionStatsRefreshSource
    global myWoTScene
    global sessionStatsHiding
    global showSessionStats
    global sessionStatsContainerSource
    
    if (showSessionStats) :        
        doShowScene2(sessionStatsContainerSource, myWoTScene)
        tNow = time.localtime()
        lastTimeInSecs = time.mktime(sessionStatsLastTime)
        nowInSecs = time.mktime(tNow)
        if ((nowInSecs - lastTimeInSecs) > sessionStatsRefreshTime):
        # refresh the Source / Hide / Show 
            if (sessionStatsHiding == False):
                Parent.Log(ScriptName, "doSessionStatsRefresh() Hide:"+sessionStatsRefreshSource) ;
                doHideScene2(sessionStatsRefreshSource, myWoTScene)
                sessionStatsLastTime = time.localtime()
                sessionStatsHiding = True
            #Endif
        else:
            #Redisplay The source after 2 Secconds
            if ((sessionStatsHiding == True) and (nowInSecs - lastTimeInSecs) > 2):
                Parent.Log(ScriptName, "doSessionStatsRefresh() Show:"+sessionStatsRefreshSource) ;
                doShowScene2(sessionStatsRefreshSource, myWoTScene)
                sessionStatsHiding = False
            #Endif
        #Endif
    else:
        doHideScene2(sessionStatsContainerSource, myWoTScene) 
    #Endif
    return

def doShowLatest():
    global myWoTScene
    global latestShowTime
    global latestRefreshTime
    global latestRefreshSleepDelay
    global latestRefreshDisplayDelay
    global latestShown
    global latestType

    LatestCheererSource="LatestCheererGrp"
    LatestFollowerSource="LatestFollowerGrp"
    LatestSubSource="LatestSubGrp"

    #Log(ScriptName, "latestShown:"+str(latestShown));
    
    if (latestShown == False) :
        #Check if its time to display
        tNow = time.localtime()
        lastTimeInSecs = time.mktime(latestShowTime)
        nowInSecs = time.mktime(tNow)
        #Log(ScriptName, "nowInSecs "+str(nowInSecs - lastTimeInSecs));
        #Log(ScriptName, "latestRefreshSleepDelay "+str(latestRefreshSleepDelay));
        if ((nowInSecs - lastTimeInSecs) > latestRefreshSleepDelay):
            ## Time to display
            Parent.Log(ScriptName, "latestType "+latestType);
            if (latestType == "Cheer"):
                latestShowTime = time.localtime()
                update_latest_bits();
                doShowScene2(LatestCheererSource, myWoTScene) 
            else:
                if (latestType == "Sub"):
                    update_latest_sub();
                    doShowScene2(LatestSubSource, myWoTScene) 
                else:
                    if (latestType == "Follow"):
                        update_latest_follower();
                        doShowScene2(LatestFollowerSource, myWoTScene) 
                    #end if
                #end if
            #end if
            latestShowTime = time.localtime()
            latestRefreshTime = time.localtime()
            latestShown = True
        #end if
    else:
        #Check if its time to Hide
        tNow = time.localtime()
        lastTimeInSecs = time.mktime(latestRefreshTime)
        nowInSecs = time.mktime(tNow)
        if ((nowInSecs - lastTimeInSecs) > latestRefreshDisplayDelay):
            ## Time to Hide
            if (latestType == "Cheer"):
                doHideScene2(LatestCheererSource, myWoTScene) 
                latestType = "Sub" ;
            else:
                if (latestType == "Sub"):
                    doHideScene2(LatestSubSource, myWoTScene) 
                    latestType = "Follow" ;
                else:
                    if (latestType == "Follow"):
                        doHideScene2(LatestFollowerSource, myWoTScene) 
                        latestType = "Cheer" ;
                    #end if
                #end if
            #end if
            latestRefreshTime = time.localtime()
            latestShown = False
        #end if
    #end if
    return    

def repeat_to_length(string_to_expand, length):
   return (string_to_expand * ((length/len(string_to_expand))+1))[:length]
   
def update_latest_bits():  
    #1234567890123456789012345678901234567890
    #|                                        |
    global CLIENT_ID
    global ACCESS_TOKEN
    global BROADCASTER_ID
    Log(ScriptName, "update_latest_bits() STart") ;
    current_time = datetime.datetime.utcnow().strftime(
            "%Y-%m-%dT%H:%M:%S.0Z"
        )
        
    command = (
        'curl -s -X GET '
        '"https://api.twitch.tv/helix/bits/leaderboard?count=2&period=week&started_at=' + current_time +'" '
        '-H "Authorization: Bearer ' + ACCESS_TOKEN + '" '
        '-H "Client-Id: ' + CLIENT_ID + '"'
        )

    Log(ScriptName, "update_latest_bits() command:"+str(command)) ;
    #Log(ScriptName, "update_latest_bits() command:"+command) ;
    # Execute curl and capture output
    response = os.popen(command).read()
    
    Parent.Log(ScriptName, "update_latest_bits() response:"+str(response)) ;
    data = json.loads(response)
    if(data.get("status")):
        ReloadSettings()
        command = (
            'curl -s -X GET '
            '"https://api.twitch.tv/helix/bits/leaderboard?count=2&period=week&started_at=' + current_time +'" '
            '-H "Authorization: Bearer ' + ACCESS_TOKEN + '" '
            '-H "Client-Id: ' + CLIENT_ID + '"'
            )

        Log(ScriptName, "update_latest_bits() command:"+str(command)) ;
        #Log(ScriptName, "update_latest_bits() command:"+command) ;
        # Execute curl and capture output
        response = os.popen(command).read()
    # end if
    jsonfile = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"LatestBits.json") ;
    # Save JSON
    f = open(jsonfile, "w")
    f.write(response)
    f.close()

    # Parse JSON
    data = json.loads(response)

    Parent.Log(ScriptName, "update_latest_bits() response:"+str(response)) ;
    if "data" in data and len(data["data"]) > 0:                
        username = data["data"][0]["user_name"]
        txtfile = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"LatestBits.txt") ;
        f = open(txtfile, "w")
        nameLen=len(username)
        if (nameLen < 20):
            paddLen=int((((20-nameLen)/2)*45)/20);
            username = repeat_to_length(" ", paddLen)+username ;
           
        f.write(username)
        f.close()
        Parent.Log(ScriptName, "Latest Bits:"+username)
        
    return

def update_latest_sub():
    global CLIENT_ID
    global ACCESS_TOKEN
    global BROADCASTER_ID
    try:
        # Curl command
        command = (
            'curl -s -X GET '
            '"https://api.twitch.tv/helix/subscriptions'
            '?broadcaster_id=' + BROADCASTER_ID +
            '&first=100" ' +
            '-H "Authorization: Bearer ' + ACCESS_TOKEN + '" '
            '-H "Client-Id: ' + CLIENT_ID + '"'
        )
        # Execute curl
        response = os.popen(command).read()
        # Save JSON response
        jsonfilename = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"LatestSub.json") ;
        json_file = open(jsonfilename, "w")
        json_file.write(response)
        json_file.close()
        # Parse JSON
        data = json.loads(response)
        # Match original shell logic
        if data.get("status") is None:
            if (
                "data" in data and
                len(data["data"]) > 0
            ):
                # Get 2nd to last subscriber
                username = data["data"][-2].get(
                    "user_name"
                )
                if username:
                    # center pad Username
                    nameLen=len(username)
                    if (nameLen < 20):
                        paddLen=int((((20-nameLen)/2)*45)/20);
                        username = repeat_to_length(" ", paddLen)+username ;
                        
                    # Save username
                    txtfilename = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"LatestSub.txt") ;
                    txt_file = open(
                        txtfilename,
                        "w"
                    )
                    txt_file.write(username)
                    txt_file.close()
                    print(username)
    except Exception as e:
        Parent.Log(ScriptName, "ERROR: " + str(e))
    return

def update_latest_follower():
    global CLIENT_ID
    global ACCESS_TOKEN
    global BROADCASTER_ID
    
    try:
        # Curl command
        command = (
            'curl -s -X GET '
            '"https://api.twitch.tv/helix/channels/followers'
            '?broadcaster_id=' + BROADCASTER_ID +
            '&first=1" '
            '-H "Authorization: Bearer ' +
            ACCESS_TOKEN + '" '
            '-H "Client-Id: ' +
            CLIENT_ID + '"'
        )
        # Execute curl
        response = os.popen(command).read()
        # Save JSON response
        json_file = open(
            "LatestFollower.json",
            "w"
        )
        json_file.write(response)
        json_file.close()
        # Parse JSON
        data = json.loads(response)
        # Match original shell logic
        if data.get("status") is None:
            if ("data" in data and
                len(data["data"]) > 0):
                username = data["data"][0].get("user_name")

                if username:
                    # center pad Username
                    nameLen=len(username)
                    if (nameLen < 20):
                        paddLen=int((((20-nameLen)/2)*45)/20);
                        username = repeat_to_length(" ", paddLen)+username ;
                        
                    # Save username
                    txtfilename = os.path.join(os.path.join(os.path.dirname(__file__), ".."),"LatestFollower.txt") ;
                    txt_file = open(
                        txtfilename,
                        "w"
                    )
                    txt_file.write(username)
                    txt_file.close()
                    Parent.Log(ScriptName, username)

    except Exception as e:
        Parent.Log(ScriptName, "ERROR: " + str(e))
    return 
    

# -----------------------------------------
# Token Validation
# -----------------------------------------
# Initial VAlidsation:
# https://id.twitch.tv/oauth2/authorize?client_id=tf3ifjholb0cms0u8t8dw26hb00fwm&redirect_uri=http://localhost&response_type=code&scope=moderator:manage:shoutouts+moderator:read:followers+bits:read+channel:read:subscriptions
#
#
def doEnsureValidToken():
    global lastAuthTokenRefresh
    global settings 
    
    # only check access Token every minute.
    tNow = time.localtime()
    lastTimeInSecs = time.mktime(lastAuthTokenRefresh)
    nowInSecs = time.mktime(tNow)
    if ((nowInSecs - lastTimeInSecs) > 300):
        lastAuthTokenRefresh = time.localtime() ;

        if not settings:
            return False

        if not settings.get("access_token"):
            return False

        now = int(time.time())

        expires_at = int(settings.get("expires_at", 0))

        if now >= (expires_at - 300):
            Parent.Log(ScriptName, "Refreshing Twitch token...")
            return RefreshToken()

    return True


def RefreshToken():
    global ACCESS_TOKEN
    global settings
    
    # settings = LoadSettings()

    cmd = (
        'curl -s -X POST '
        '"https://id.twitch.tv/oauth2/token" '
        '-d "grant_type=refresh_token" '
        '-d "refresh_token=%s" '
        '-d "client_id=%s" '
        '-d "client_secret=%s"'
    ) % (
        settings["refresh_token"],
        settings["client_id"],
        settings["client_secret"]
    )

    response = os.popen(cmd).read()

    try:

        data = json.loads(response)

        if "access_token" not in data:
            Parent.Log(ScriptName, response)
            return False

        settings["access_token"] = data["access_token"]

        if "refresh_token" in data:
            settings["refresh_token"] = data["refresh_token"]

        settings["expires_at"] = (
            int(time.time()) +
            int(data["expires_in"])
        )

        ACCESS_TOKEN=settings["refresh_token"] ;
        SaveSettings(settings)

        Parent.Log(ScriptName, "Token refreshed")

        return True

    except Exception as ex:

        Parent.Log(ScriptName, str(ex))
        Parent.Log(ScriptName, response)

    return False


# -----------------------------------------
# Twitch API Helpers
# -----------------------------------------

def GetAccessToken():

    if not doEnsureValidToken():
        return None

    settings = LoadSettings()

    return settings["access_token"]


def TwitchGET(url):

    settings = LoadSettings()

    token = GetAccessToken()

    if not token:
        return None

    cmd = (
        'curl -s '
        '-H "Authorization: Bearer %s" '
        '-H "Client-Id: %s" '
        '"%s"'
    ) % (
        token,
        settings["client_id"],
        url
    )

    return os.popen(cmd).read()


def TwitchPOST(url):

    settings = LoadSettings()

    token = GetAccessToken()

    if not token:
        return None

    cmd = (
        'curl -s -X POST '
        '-H "Authorization: Bearer %s" '
        '-H "Client-Id: %s" '
        '"%s"'
    ) % (
        token,
        settings["client_id"],
        url
    )

    return os.popen(cmd).read()


# -----------------------------------------
# Example Functions
# -----------------------------------------

def GetUserInfo():

    response = TwitchGET(
        "https://api.twitch.tv/helix/users"
    )

    Parent.Log(ScriptName, response)


def GetFollowers(broadcaster_id, moderator_id):

    url = (
        "https://api.twitch.tv/helix/channels/followers"
        "?broadcaster_id=%s"
        "&moderator_id=%s"
    ) % (
        broadcaster_id,
        moderator_id
    )

    return TwitchGET(url)


def GetSubscriptions(broadcaster_id):

    url = (
        "https://api.twitch.tv/helix/subscriptions"
        "?broadcaster_id=%s"
    ) % broadcaster_id

    return TwitchGET(url)


def SendShoutout(
        from_broadcaster_id,
        to_broadcaster_id,
        moderator_id):

    url = (
        "https://api.twitch.tv/helix/chat/shoutouts"
        "?from_broadcaster_id=%s"
        "&to_broadcaster_id=%s"
        "&moderator_id=%s"
    ) % (
        from_broadcaster_id,
        to_broadcaster_id,
        moderator_id
    )

    return TwitchPOST(url)
    
    
#---------------------------------------
# Load the settings from JSON
#---------------------------------------
def ReloadSettings():
    global CLIENT_ID
    global CLIENT_SECRET
    global BROADCASTER_ID
    global ACCESS_TOKEN
    global settings
    global myWoTScene
    global sessionStatsRefreshTime
    global sessionStatsRefreshSource
    global showSessionStats
    global sessionStatsContainerSource
    global bitGirlsPromoSource
    
    Parent.Log(ScriptName, "Reloading settings")
    settings = LoadSettings() ;
          
    # Twitch Settings
    if(settings.get("client_id")):
        CLIENT_ID = settings["client_id"]
    if(settings.get("client_secret")):
        CLIENT_SECRET = settings["client_secret"]
    if(settings.get("access_token")):
        ACCESS_TOKEN = settings["access_token"]
    if(settings.get("broadcaster_id")):
        BROADCASTER_ID = settings["broadcaster_id"]
    # Useful Scenes
    if(settings.get("scenes_my_wot_scene")):
        myWoTScene = settings["scenes_my_wot_scene"]
    # Session Stats Time 
    if(settings.get("session_stats_timer")):
        sessionStatsRefreshTime = int(settings["session_stats_timer"])
    if(settings.get("session_stats_source")):
        sessionStatsRefreshSource = settings["session_stats_source"]
    showSessionStats = settings["display_session_stats"] 
    if(settings.get("session_stats_container_source")):
        sessionStatsContainerSource = settings["session_stats_container_source"] 
    if(settings.get("bit_girls_promo_source")):
        bitGirlsPromoSource = settings["bit_girls_promo_source"] 
            
    Parent.Log(ScriptName, "Reloading finished")
    return
#---------------------------
#   [Optional] ScriptToggled (Notifies you when a user disables your script or enables it)
#---------------------------
def ScriptToggled(state):
    if (state):
        Log(ScriptName,":Enabled");
        ReloadSettings();
    else:
        Log(ScriptName,":Disabled");
    return
