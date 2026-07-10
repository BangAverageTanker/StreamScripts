CMDPATH=`dirname $0`
cd $CMDPATH
TIME=`date +"%Y-%m-%dT%H:%M:%S.0Z"`
curl -s -X GET "https://api.twitch.tv/helix/bits/leaderboard?count=2&period=day&started_at=$TIME" \
-H 'Authorization: Bearer epg3w48rryid5tbbz9fxwuzg928dxk' \
-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm' >| LatestBits.json
status=`cat LatestBits.json | jq .status`

if [ "$status" == "401" ]
then
	AuthToken=`cat Test1/settings.json | jq -r .access_token`
	curl -s -X GET "https://api.twitch.tv/helix/bits/leaderboard?count=2&period=day&started_at=$TIME" \
	-H 'Authorization: Bearer '$AuthToken \
	-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| LatestBits.json
	status=`cat LatestBits.json |jq .status`
fi

if [ "$status" == "null" ]
then 
	cat LatestBits.json | jq -r .data[0].user_name >| IsLatest.txt
	nullCount=`grep ^null$ IsLatest.txt| wc -l`
	if [ $nullCount -eq 0 ]
	then 
		LatestBits=`cat IsLatest.txt`
		rm -f LatestBits.txt
		LatestBitsLen=`echo -n $LatestBits| wc -c`
		echo "LatestBitsLen:"$LatestBitsLen
		MaxLen=20
		Padding=`expr $MaxLen - $LatestBitsLen`
		echo "Padding 0:"$Padding
		Padding=`expr $Padding / 2`
		echo "Padding 1:"$Padding
        Padding=`expr $Padding \* 45`
		echo "Padding 2:"$Padding
		Padding=`expr $Padding / 20`
		echo "Padding:"$Padding
		printf '%0.s ' $(seq 1 $Padding) >| LatestBits.txt
		echo $LatestBits >> LatestBits.txt
		rm -f IsLatest.txt
	else
		rm -f IsLatest.txt
		LatestBits=`cat LatestBits.txt`
		rm -f LatestBits.txt
		LatestBitsLen=`echo $LatestBits | wc -c`
		MaxLen=20
		Padding=`expr $MaxLen - $LatestBitsLen`
		Padding=`expr $Padding / 2`
		Padding=`expr $Padding \* 45`
		Padding=`expr $Padding / 20`
		printf '%0.s ' $(seq 1 $Padding) >| LatestBits.txt
		echo $LatestBits >> LatestBits.txt
	fi 
	cat LatestBits.txt
fi
