# Hava Durumu & Kıyafet Önerisi Uygulaması 🌤️👗

Bu proje, OpenWeatherMap API kullanarak seçilen şehir için güncel hava durumu verisini çeker ve hava koşullarına göre kullanıcıya detaylı kıyafet önerilerinde bulunan Streamlit tabanlı interaktif bir web uygulamasıdır.

---

## Özellikler

- Güncel sıcaklık, nem, rüzgar hızı ve hava durumu bilgisi  
- UV indeksi bilgisi ve güneş koruyucu önerileri  
- Hava durumuna göre detaylı ve giysisel kıyafet önerileri  
- Açık ve koyu tema desteği  
- Doğal ve canlı Lottie animasyonları  
- Kullanıcı dostu ve modern arayüz  

---

## Teknolojiler

- Python 3.x  
- Streamlit  
- Requests  
- streamlit-lottie  
- OpenWeatherMap API  
- dotenv  

--- 
## Kurulum ve Çalıştırma

1. Depoyu klonlayın:  
```bash
git clone https://github.com/kullaniciadi/proje-adi.git
cd proje-adi 

python -m venv .venv
# Windows:
.\.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate
 
pip install -r requirements.txt 

OPENWEATHER_API_KEY=senin_api_anahtarin 

streamlit run streamlit_app.py 