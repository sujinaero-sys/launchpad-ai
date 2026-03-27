import paho.mqtt.client as mqtt, json

latest = {}

def on_msg(c,u,msg):
    global latest
    latest = json.loads(msg.payload)

def get_data():
    return latest

c = mqtt.Client()
c.connect("broker.hivemq.com",1883)
c.subscribe("launchpad")
c.on_message = on_msg

import threading
threading.Thread(target=c.loop_forever,daemon=True).start()
