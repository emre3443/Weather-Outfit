import streamlit as st
import requests
from streamlit_lottie import st_lottie
from weather_api import get_current_weather, get_uv_index
from utils import get_outfit_recommendation

st.set_page_config(page_title="Hava Durumu & Kıyafet Önerisi", layout="centered")


tema = st.radio("Tema seçin:", ["Açık Tema", "Koyu Tema"], index=1)

if tema == "Açık Tema":
    arka_plan = "https://images.unsplash.com/photo-1502082553048-f009c37129b9?auto=format&fit=crop&w=1350&q=80"  # açık ton
    yazı_rengi = "#222222"
else:
    arka_plan = "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1350&q=80"  # koyu ton
    yazı_rengi = "white"


css = f"""
<style>
    .stApp {{
        background-image: url('{arka_plan}');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        color: {yazı_rengi} !important;
        font-size: 22px !important;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif !important;
    }}

    h1, h2, h3, h4, h5, h6 {{
        color: {yazı_rengi} !important;
    }}

    .css-1aumxhk, .css-1v0mbdj, .css-1v0mbdj span {{
        color: {yazı_rengi} !important;
        font-size: 22px !important;
    }}

    /* Animasyon boyutu ve şeffaflığı */
    .lottie-animation {{
        width: 150px !important;
        opacity: 0.7;
    }}
</style>
"""

st.markdown(css, unsafe_allow_html=True)

st.title("🌤️ Hava Durumu & Kıyafet Önerisi")
st.markdown("Güncel hava durumu ve kıyafet önerileri")

şehir = st.text_input("Şehir Giriniz:", value="Istanbul")

if st.button("Hava Durumunu Getir"):
    with st.spinner("Veriler yükleniyor..."):
        hava = get_current_weather(şehir)
        if not hava:
            st.error("❌ Hava durumu alınamadı, şehir adını kontrol edin.")
        else:
            lat = hava["coord"]["lat"]
            lon = hava["coord"]["lon"]
            uv = get_uv_index(lat, lon)
            uv_index = uv.get("value") if uv else None

            st.subheader(f"📍 {şehir.capitalize()} için güncel hava durumu")
            st.write(f"🌡️ Sıcaklık: {hava['main']['temp']} °C (Hissedilen: {hava['main']['feels_like']} °C)")
            st.write(f"🌬️ Rüzgar Hızı: {hava['wind']['speed']} m/s")
            st.write(f"☁️ Durum: {hava['weather'][0]['description'].capitalize()}")
            st.write(f"💧 Nem: {hava['main']['humidity']}%")
            if uv_index is not None:
                st.write(f"☀️ UV İndeksi: {uv_index}")


            def load_lottieurl(url: str):
                r = requests.get(url)
                if r.status_code != 200:
                    return None
                return r.json()

            animasyon_url = "https://assets3.lottiefiles.com/packages/lf20_w51pcehl.json"  # Bulutlu animasyon
            animasyon = load_lottieurl(animasyon_url)
            if animasyon:
                st_lottie(animasyon, speed=1, loop=True, height=150, key="hava_anim")

            öneriler = get_outfit_recommendation(hava, uv_index)
            st.subheader("👗 Kıyafet Önerileri")
            for o in öneriler:
                st.write(f"- {o}")
