CMDPATH=`dirname $0`
cd $CMDPATH
curl -s -X GET 'https://api.twitch.tv/helix/channels/followers?broadcaster_id=80515877&first=1' \
-H 'Authorization: Bearer epg3w48rryid5tbbz9fxwuzg928dxk' \
-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| LatestFollower.json
status=`cat LatestFollower.json | jq .status`

if [ "$status" == "401" ]
then
	AuthToken=`cat Test1/settings.json | jq -r .access_token`
	curl -s -X GET 'https://api.twitch.tv/helix/channels/followers?broadcaster_id=80515877&first=1' \
	-H 'Authorization: Bearer '$AuthToken \
	-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| LatestFollower.json
	status=`cat LatestFollower.json |jq .status`
fi

if [ "$status" == "null" ]
then 
	LatestFollower=`cat LatestFollower.json | jq -r .data[].user_name`
	LatestFollowerLen=`echo $LatestFollower | wc -c`
	MaxLen=20
	Padding=`expr $MaxLen - $LatestFollowerLen`
	Padding=`expr $Padding \* 3`
	Padding=`expr $Padding / 2`
	printf '%0.s ' $(seq 1 $Padding) >| LatestFollower.txt
	echo $LatestFollower >> LatestFollower.txt
	# cat LatestFollower.json |jq -r .data[].user_name >| LatestFollower.txt
	cat LatestFollower.txt
fi
