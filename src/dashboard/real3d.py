import streamlit as st, pydeck as pdk, random, time
import pandas as pd

st.set_page_config(layout="wide")
st.title("?? Launchpad Digital Twin 3D")

def data():
    return {
        "temperature":random.randint(40,80),
        "pressure":random.randint(30,60),
        "vibration":random.uniform(0.1,0.7),
        "flow_rate":random.randint(80,120)
    }

def color(d):
    if d["vibration"]>0.5:return [255,0,0]
    elif d["vibration"]>0.3:return [255,165,0]
    return [0,255,0]

ph=st.empty()

while True:
    d=data()
    c=color(d)

    df=pd.DataFrame({
        "lat":[13.7],
        "lon":[80.2],
        "h":[200],
        "c":[c]
    })

    layer=pdk.Layer("ColumnLayer",df,
        get_position='[lon,lat]',
        get_elevation='h',
        get_fill_color="c",
        radius=50)

    view=pdk.ViewState(latitude=13.7,longitude=80.2,zoom=14,pitch=60)

    with ph.container():
        st.write(d)
        st.pydeck_chart(pdk.Deck(layers=[layer],initial_view_state=view))

    time.sleep(2)
