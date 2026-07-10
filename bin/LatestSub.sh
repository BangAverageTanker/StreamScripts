CMDPATH=`dirname $0`
cd $CMDPATH
curl -s -X GET 'https://api.twitch.tv/helix/subscriptions?broadcaster_id=80515877&first=100' \
-H 'Authorization: Bearer epg3w48rryid5tbbz9fxwuzg928dxk' \
-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm' >| LatestSub.json
status=`cat LatestSub.json | jq .status`

if [ "$status" == "401" ]
then
	AuthToken=`cat Test1/settings.json | jq -r .access_token`
	curl -s -X GET 'https://api.twitch.tv/helix/subscriptions?broadcaster_id=80515877&first=100' \
	-H 'Authorization: Bearer '$AuthToken \
	-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| LatestSub.json
	status=`cat LatestSub.json |jq .status`
fi


if [ "$status" == "null" ]
then 
	#cat LatestSub.json | jq -r .data[].user_name | grep -v BangAverageTanker | tail -1 >| LatestSub.txt
	rm -f LatestSub.txt
	LatestSub=`cat LatestSub.json | jq -r .data[].user_name | grep -v BangAverageTanker | tail -1`
	LatestSubLen=`echo $LatestSub | wc -c`
	MaxLen=20
	Padding=`expr $MaxLen - $LatestSubLen`
	Padding=`expr $Padding \* 3`
	Padding=`expr $Padding / 2`
	echo $Padding
	printf '%0.s ' $(seq 1 $Padding) >| LatestSub.txt
	echo $LatestSub >> LatestSub.txt
	cat LatestSub.txt
fi
