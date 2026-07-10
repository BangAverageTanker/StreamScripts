#---------------------------------------
# Import Libraries
#---------------------------------------
import sys
import os
import codecs
import clr
import time
import json
import urllib
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

#-----------------------------------------------------
# Script Information
# Ver 1.0.2 - Corwynn Fix - allow @ in username
# Ver 1.0.3 - Auto refresh twitch acess tokens.
# Ver 2.0   - New SO animations
# Ver 3.0   - Auto SH from Followed Channels list.
#-----------------------------------------------------
ScriptName = "Graphical Shout Out"
Website = ""
Description = "Auto Shout Out Command - compares channel users to a known list of streamers"
Creator = "Slimez40k/BangAverageTanker"
Version = "3.0"

#---------------------------------------
# Set Variables
#---------------------------------------
command = "!so"
HELP = "help"
commandPermission = "Moderator"
commandInfo = "Graphical Shout Out Command - Shows streamers profile pic on screen (OBS)"

useBoth = True
isFromTwitch = True
isFromDiscord = True
isFromBot = False
showHelpAndQuit = False
timerRunning = False
channelName = ""
obsScene = "2 WOT Stream"
displayProfilePic = True
displayText = True
displayFrame = True
playAudio = True
textColour = "Blue"
authToken = ""
chatters=[] 
followedChannels={}

#---------------------------------------
# Intialize Data (Only called on Load)
#---------------------------------------
def Init():
    loadSettingsFile(__file__, filename='settings.json')
    loadFollowed(__file__, filename='FollowedChannels.json')
    return
 
#---------------------------------------
# Execute Data / Process Messages
#---------------------------------------
def Execute(data):
    global isFromTwitch
    global isFromDiscord
    global showHelpAndQuit
    global chatters
    global channelName
    
    if (data.IsChatMessage()):
        if (checkPermissionToRun(data)):
            if(not useBoth):
                isFromTwitch = data.IsFromTwitch()
                isFromDiscord = data.IsFromDiscord()
            else:
                isFromTwitch = useBoth
                isFromDiscord = useBoth
            parseParameters(data)
            doPreConfig() 
            if(showHelpAndQuit):
                showHelp()
            else:
                doAutoSO()
            # End If
        else:
            #Check if chatter is a streamer and needs an auto SO.
            user = data.User.lower();
            Parent.Log(ScriptName, "checking user:"+user) ;
            Parent.Log(ScriptName, "checking user:"+str(chatters.count(user))) ;
            if (chatters.count(user) == 0):
                Parent.Log(ScriptName, user+ "not checked") ;
               
                streamer= ""
                for s in followedChannels :
                    Parent.Log(ScriptName, str(s)) ;
                    streamer = s["broadcaster_login"]
                    Parent.Log(ScriptName, "check ["+streamer+"] = ["+user+"]") ;
                    if (streamer == user):
                        channelName = user ;
                        doAutoSO() ;
                        break;
                    # End If
                # End for
            # End If 
            chatters.append(user);
        # End If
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
    global textColour
    global displayProfilePic
    global displayText
    global displayFrame
    global playAudio
    global authToken
    global obsScene
    
    Parent.Log(ScriptName, "Reloading settings")
    parsedData = json.loads(jsonData)
         
    if("textColour" in parsedData):
        textColour = parsedData["textColour"]
    if("displayProfilePic" in parsedData):
        displayProfilePic = parsedData["displayProfilePic"]
    if("displayText" in parsedData):
        displayText = parsedData["displayText"]
    if("displayFrame" in parsedData):
        displayFrame = parsedData["displayFrame"]
    if("playAudio" in parsedData):
        playAudio = parsedData["playAudio"]
    if("authToken" in parsedData):
        authToken = parsedData["authToken"]
    if("obsScene" in parsedData):
        obsScene = parsedData["obsScene"]
      
    Parent.Log(ScriptName, "Reloading finished")
    return

def parseParameters(data):
    global channelName 
    global showHelpAndQuit

    paramCount = data.GetParamCount()
    
    if(paramCount == 2):
        channelName = data.GetParam(1)
    else:
        showHelpAndQuit
    #end if
    return

    
def checkPermissionToRun(data):
    global command
    global commandPermission
    global commandInfo
    
    result = data.GetParam(0).lower() == command
    result = result and not Parent.IsOnCooldown(ScriptName, command)
    result = result and Parent.HasPermission(data.User, commandPermission, commandInfo)
    return result

def doPreConfig():
    global displayProfilePic
    global displayText
    global displayFrame
    global playAudio
    global obsScene
    global authToken
    global showHelpAndQuit
    
    Parent.SetOBSSourceRender("so_profile", displayProfilePic, obsScene, callback)
    Parent.SetOBSSourceRender("so_streamer", displayText, obsScene, callback)
    Parent.SetOBSSourceRender("so_frame", displayFrame, obsScene, callback)
    Parent.SetOBSSourceRender("so_voice", playAudio, obsScene, callback)

    if (obsScene == ""):
        sendMessage("You need to set a valid OBS Scene[%s]" %(obsScene))
        showHelpAndQuit = True 
    #End if
    #if (authToken == ""):
    #    sendMessage("You need to set a valid Authentication Token")
    #    showHelpAndQuit = True 
    #End if
    return    
    
def doAutoSO():
    global channelName
    global obsScene
    
    user = channelName.replace("@", "")
    if user is not None :
        
        game = getChannelGame(user)
        if game != "":
            sendMessage("Go check out %s at https://www.twitch.tv/%s and leave a follow - they are such an awesome streamer I guarantee you'll enjoy. Last seen streaming %s (https://www.twitch.tv/directory/game/%s)" % (user, user, game, urllib.quote(game)))
            time.sleep(2)
            Parent.SetOBSSourceRender("so", True, obsScene, callback)
            time.sleep(8)
            Parent.SetOBSSourceRender("so", False, obsScene, callback)
        else:
            sendMessage("Are you sure %s is a streamer ?" %(user))
        #End if
        chatters.append(user);
    else:
        sendMessage("You should shout out a streamer")
    #End if
    
    return

def showHelp():
    sendMessage("!so <twitch user>")
    sendMessage("do a Graphical Shout Out.")
    return

def sendMessage(message):
    if(isFromTwitch):
        Parent.SendTwitchMessage(message)

    if(isFromDiscord):
        Parent.SendDiscordMessage(message)

    Parent.Log(ScriptName, message)
    return

def getChannelGame(channel):
    global authToken
    game = ""
    accessToken = authToken
    if (accessToken != ""):
        headers = {
            'Accept': 'application/vnd.twitchtv.v3+json',
            'Client-Id': 'tf3ifjholb0cms0u8t8dw26hb00fwm',
            'Authorization': 'Bearer {}'.format(accessToken)
            }
        url="https://api.twitch.tv/helix/users?login="+channel.lower()
        result=Parent.GetRequest(url,headers)
        pr = json.loads(result)
        status = pr["status"]
    else:
       	status = 401
    # end if
    
    if status == 401:
        authHeaders ={}
        content = {}
        sendMessage("Access Token Has expired:refreshing");
        url="https://id.twitch.tv/oauth2/token?client_id=tf3ifjholb0cms0u8t8dw26hb00fwm&client_secret=6d6s8p9o8otgwj38opidwgmvcqlm58&grant_type=client_credentials"
        result=Parent.PostRequest(url, authHeaders, content, True)
        pr = json.loads(result)
        status = pr["status"]
        sendMessage("status:"+str(status));
        if pr["status"] == 200:
            response = json.loads(pr["response"])
            accessToken = response["access_token"]
            authToken = accessToken;
            doSaveSettings()
            #for data in dataList:
            sendMessage("Access Token refreshed");
            headers = {
                'Accept': 'application/vnd.twitchtv.v3+json',
                'Client-Id': 'tf3ifjholb0cms0u8t8dw26hb00fwm',
                'Authorization': 'Bearer {}'.format(accessToken)
                }
            url="https://api.twitch.tv/helix/users?login="+channel.lower()
            result=Parent.GetRequest(url,headers)
            pr = json.loads(result)
            status = pr["status"]
        # end if     
    #end if    
    
    if pr["status"] == 200:
        response = json.loads(pr["response"])
        dataList = response["data"]
        for data in dataList:
            id=data["id"]
            profileURL=data["profile_image_url"]
            # Now get the "Game played"
            #
            url="https://api.twitch.tv/helix/channels?broadcaster_id="+id
            result=Parent.GetRequest(url,headers)
            pr = json.loads(result)
            if pr["status"] == 200:
                response = json.loads(pr["response"])
                dataList = response["data"]
                for data in dataList:
                    game=data["game_name"]
                #end for
                #
                # Now Write HTML Files for OBS Sources
                #
                if game != "" :
                    WriteSoHtml(profileURL)
                    WriteSoStreamerHtml(channel, game)
                #end if        
            #end if
        #end for
    else:
        if pr["status"] == 401:
            sendMessage("Access Token Has expired")
        else:    
            sendMessage("api error: status: [%d]" % (status))
        #end if
    #end if
    
    return game    
    
def loadSettingsFile(base, filename):
    try:
        with codecs.open(os.path.join(os.path.dirname(base), filename), encoding='utf-8-sig') as jsonData:
            ReloadSettings(jsonData.read())
            return
    except Exception as e:
        Parent.Log(ScriptName, "Error loading %s: %s" % (filename, str(e)))
        return

def WriteSoHtml(profilePic):
    filename="so.html"
    subdir="so_colatteral"
    fullFilePath = os.path.join(os.path.join(os.path.dirname(__file__), subdir), filename)
    f = open(fullFilePath, "w")
    f.write("<!DOCTYPE html>\n")
    f.write("<html>\n")
    f.write("<head>\n")
    f.write("<meta http-equiv=\"refresh\" content=\"2\">\n")
    f.write("<style>\n")
    f.write("body {\n")
    f.write("   background-color: blue;\n")
    f.write("    background-image: url('"+profilePic+" ')\n")
    f.write("}\n")
    f.write("</style>\n")
    f.write("</head>\n")
    f.write("<body>\n")
    f.write("</body>\n")
    f.write("</html>\n")
    f.close()
    return

def WriteSoStreamerHtml(name, game):
    global textColour
    filename="so_streamer.html"
    subdir="so_colatteral"
    fullFilePath = os.path.join(os.path.join(os.path.dirname(__file__), subdir), filename)
    fontColour=textColour
    f = open(fullFilePath, "w")
    f.write("<!DOCTYPE html>\n")
    f.write("<html>\n")
    f.write("<head>\n")
    f.write("<meta http-equiv=\"refresh\" content=\"2\">\n")
    f.write("<style>\n")
    f.write("body {background-color: blue;}\n")
    f.write("h2 {\n")
    f.write("   font-family: Arial, Helvetica, sans-serif;\n")
    f.write("    color: "+fontColour+";\n")
    f.write("    text-align: center;\n")
    f.write("    font-size: 50px;\n")
    f.write("    text-shadow: -3px 3px 0 #000,\n")    
    f.write("                  3px 3px 0 #000,\n")
    f.write("                  3px -3px 0 #000;\n")
    f.write("}\n")
    f.write("</style>\n")
    f.write("</head>\n")
    f.write("<body>\n")
    f.write("<p>\n")
    f.write("<h2>Check out this streamer!</h2>\n")
    f.write("<br><br><br><br><br><br><br><br><br><br>\n")
    f.write("<h2> "+name+" <br> streaming <br> "+game+"</h2>\n")
    f.write("</p>\n")
    f.write("</body>\n")
    f.write("</html>\n")
    f.close()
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

def getAuthToken():
    ReadMeFile = "https://twitchapps.com/tokengen/" 
    os.startfile(ReadMeFile)
    return

def doSaveSettings():
    global textColour
    global displayProfilePic
    global displayText
    global displayFrame
    global playAudio
    global authToken
    global obsScene
    fullFilePath=os.path.join(os.path.dirname(__file__),"settings.json")
    f = open(fullFilePath, "w")
    f.write("{\n")
    f.write("\"textColour\": \""+textColour+"\",\n");
    
    if (displayProfilePic == True):
        f.write("\"displayProfilePic\": true,\n")
    else:
        f.write("\"displayProfilePic\": false,\n")
    
    if (displayText == True):
        f.write("\"displayText\": true,\n")
    else:
        f.write("\"displayText\": false,\n")
    
    if (displayFrame == True):
        f.write("\"displayFrame\": true,\n")
    else:
        f.write("\"displayFrame\": false,\n")
    
    if (playAudio == True):
        f.write("\"playAudio\": true,\n")
    else:
        f.write("\"playAudio\": false,\n")
    
    f.write("\"authToken\": \""+authToken+"\",\n")
    f.write("\"obsScene\": \""+obsScene+"\"\n")
    f.write("}\n")
    f.close()
    return 
    
def loadFollowed(base, filename):
    global followedChannels
    try:
        with codecs.open(os.path.join(os.path.join(os.path.dirname(base),'..'), filename), encoding='utf-8-sig') as jsonData:
            followedChannels = json.loads(jsonData.read())
            Parent.Log(ScriptName, "Followed Channels Count:"+str(len(followedChannels)));
            return
    except Exception as e:
        Parent.Log(ScriptName, "Error loading %s: %s" % (filename, str(e)))
        return
