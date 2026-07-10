CMDPATH=`dirname $0`
cd $CMDPATH
##AuthToken=`cat AccessToken.json |jq -r .access_token`
AuthToken=goo5dywom45zuvwqca5xfuyp8gbayh
# Get the First page of followers
curl -s -X GET 'https://api.twitch.tv/helix/channels/followed?user_id=80515877&first=100' \
-H 'Authorization: Bearer '$AuthToken \
-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| ChannelsFollowed.json
status=`cat ChannelsFollowed.json |jq .status`

if [ "$status" == "401" ]
then
	AuthToken=`cat Test1/settings.json | jq -r .access_token`
	curl -s -X GET 'https://api.twitch.tv/helix/channels/followed?user_id=80515877&first=100' \
	-H 'Authorization: Bearer '$AuthToken \
	-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| ChannelsFollowed.json
	status=`cat ChannelsFollowed.json |jq .status`
fi

if [ "$status" == "null" ]
then 
	page=100
	total=`cat ChannelsFollowed.json|jq -r .total`
	>| FollowedChannels.json
	echo "[" >> FollowedChannels.json
	while [ $page -le $total ]
	do
		##echo "Page:"$page
		cursor=`cat ChannelsFollowed.json|jq -r .pagination.cursor`
		##cat ChannelsFollowed.json|jq .data[] >> FollowedChannels.json
		cat ChannelsFollowed.json | jq .data | grep -v "^\[" | grep -v "^\]" >> FollowedChannels.json
		echo "," >> FollowedChannels.json
		
	    curl -s -X GET 'https://api.twitch.tv/helix/channels/followed?user_id=80515877&first=100&after='$cursor \
		-H 'Authorization: Bearer '$AuthToken \
		-H 'Client-Id: tf3ifjholb0cms0u8t8dw26hb00fwm'  >| ChannelsFollowed.json 
	
		page=`expr $page + 100`
	done
	cat ChannelsFollowed.json | jq .data | grep -v "^\[" | grep -v "^\]" >> FollowedChannels.json
	echo "]" >> FollowedChannels.json
fi