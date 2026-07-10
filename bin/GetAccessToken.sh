AccessToken=`curl -s -X POST 'https://id.twitch.tv/oauth2/token' \
-H 'Content-Type: application/x-www-form-urlencoded' \
-d 'client_id=tf3ifjholb0cms0u8t8dw26hb00fwm&client_secret=6d6s8p9o8otgwj38opidwgmvcqlm58&grant_type=client_credentials'`
echo $AccessToken | jq

echo $AccessToken | jq >| AccessToken.json
