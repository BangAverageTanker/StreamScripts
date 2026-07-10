CMDPATH=`dirname $0`
cd $CMDPATH
##AuthToken=`cat AccessToken.json |jq -r .access_token`
AuthToken=epg3w48rryid5tbbz9fxwuzg928dxk
# Get the First page of followers
curl -s -X GET 'https://api.twitch.tv/helix/channels/followers?broadcaster_id=80515877&first=100' \
-H 'Authorization: Bearer '$AuthToken \
-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| AllFollowers.json
status=`cat AllFollowers.json |jq .status`

if [ "$status" == "401" ]
then
	AuthToken=`cat Test1/settings.json | jq -r .access_token`
	curl -s -X GET 'https://api.twitch.tv/helix/channels/followers?broadcaster_id=80515877&first=100' \
	-H 'Authorization: Bearer '$AuthToken \
	-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| AllFollowers.json
	status=`cat AllFollowers.json |jq .status`
fi

if [ "$status" == "null" ]
then 
	page=100
	total=`cat AllFollowers.json|jq -r .total`
	>| 
	AllMyFollowers.json
	echo "[" >> AllMyFollowers.json
	while [ $page -le $total ]
	do
		##echo "Page:"$page
		cursor=`cat AllFollowers.json|jq -r .pagination.cursor`
		##cat ChannelsFollowed.json|jq .data[] >> FollowedChannels.json
		cat AllFollowers.json | jq .data | grep -v "^\[" | grep -v "^\]" >> AllMyFollowers.json
		echo "," >> AllMyFollowers.json

		curl -s -X GET 'https://api.twitch.tv/helix/channels/followers?broadcaster_id=80515877&first=100&after='$cursor \
		-H 'Authorization: Bearer '$AuthToken \
		-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| AllFollowers.json
	
		page=`expr $page + 100`
	done
	cat AllFollowers.json | jq .data | grep -v "^\[" | grep -v "^\]" >> AllMyFollowers.json
	echo "]" >> AllMyFollowers.json
fi