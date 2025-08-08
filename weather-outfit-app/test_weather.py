import streamlit as st
from streamlit_lottie import st_lottie
import requests

def load_lottie_url(url):
    r = requests.get(url)
    if r.status_code != 200:
        return None
    return r.json()

st.title("Animasyon Testi")

lottie_url = "https://assets2.lottiefiles.com/packages/lf20_touohxv0.json"
lottie_json = load_lottie_url(lottie_url)

if lottie_json:
    st_lottie(lottie_json, speed=1, width=300, height=300)
else:
    st.write("Animasyon yüklenemedi.")

