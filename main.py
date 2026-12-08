from twilio.rest import Client
import os
import json
no="+17372212163"
account_sid = os.environ.get("ACCOUNT_SID")
auth_token = os.environ.get("OWM_API_KEY")
# account_sid = "AC30549c3c1f266e44cad30e4dc491ad0d"
# auth_token = "c08ee3a50d2bf6e61fb936085200c500"
client = Client(account_sid, auth_token)

with open("weather_data.json","r") as f:
    data = json.load(f)

weather_id = data["list"][0]["weather"][0]["id"]
print(weather_id)
will_rain = False
weather_list = [data["list"][i]["weather"][0] for i in range(4)]
for weather in weather_list:
    print(weather["description"])
    print(weather["id"])
    if int(weather["id"]) < 700:
        will_rain = True

    if will_rain:

        message = client.messages.create(
            to="+917021653892",
            from_="+17372212163",
            body="sms_appointment_reminders",
        )

        print(message.sid)
    else:
        client = Client(account_sid, auth_token)

        message = client.messages.create(
            to="+917021653892",
            from_="+17372212163",
            body="sms_event_notifications",
        )

        print(message.sid)
        print(message.sid)
