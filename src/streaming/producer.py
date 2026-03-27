import paho.mqtt.client as mqtt, json, time, random

c = mqtt.Client()
c.connect("broker.hivemq.com",1883)

while True:
    d = {
        "temperature": random.randint(40,80),
        "pressure": random.randint(30,60),
        "vibration": round(random.uniform(0.1,0.7),2),
        "flow_rate": random.randint(80,120)
    }
    c.publish("launchpad",json.dumps(d))
    print("Sent",d)
    time.sleep(2)
