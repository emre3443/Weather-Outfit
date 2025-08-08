def get_outfit_recommendation(weather_json, uv_index=None):
    öneriler = []

    main = weather_json["main"]
    wind = weather_json["wind"]
    weather_desc = weather_json["weather"][0]["description"].lower()

    sıcaklık = main["temp"]
    hissedilen = main["feels_like"]
    nem = main["humidity"]
    rüzgar = wind["speed"]


    if hissedilen >= 35:
        öneriler.append("☀️ Çok sıcak! İnce, açık renkli, nefes alan kumaşlar (pamuk, keten) tercih et.")
        öneriler.append("👕 Kısa kollu tişörtler veya atletler ideal.")
        öneriler.append("🩳 Şort, hafif ve rahat kesim pantolonlar uygun.")
        öneriler.append("🧢 Geniş kenarlı şapka ve güneş gözlüğü kullan.")
        öneriler.append("🧴 Güneş koruyucu kremi düzenli uygula.")
        öneriler.append("🥤 Bol su iç, susuz kalmamaya dikkat et.")
    elif hissedilen >= 25:
        öneriler.append("🌤️ Hava sıcak. Kısa kollu gömlek veya tişört ve ince pantolon tercih edebilirsin.")
        öneriler.append("👟 Rahat spor ayakkabılar uygundur.")
        öneriler.append("🧥 Hafif bir hırka yanına alabilirsin, özellikle akşamları serin olabilir.")
        öneriler.append("🍹 Bol sıvı tüketmeyi unutma.")
    elif hissedilen >= 15:
        öneriler.append("🌥️ Hafif serin. Uzun kollu gömlek veya ince kazak giy.")
        öneriler.append("👖 Jean veya kumaş pantolon iyi bir tercih.")
        öneriler.append("🧥 İnce ceket, trençkot ya da hafif mont giyebilirsin.")
        öneriler.append("🧣 Hafif atkı veya şal ekleyebilirsin.")
    elif hissedilen >= 5:
        öneriler.append("🌬️ Serin. Kalın kazak, sweatshirt veya polar giy.")
        öneriler.append("🧥 Kalın mont veya kaban şart.")
        öneriler.append("🧤 Eldiven, bere ve atkı kullanman önerilir.")
        öneriler.append("👢 Su geçirmez bot ya da kalın deri ayakkabılar uygundur.")
    else:
        öneriler.append("❄️ Çok soğuk! Termal içlik, kalın kazak ve kat kat giyin.")
        öneriler.append("🧥 Astarı kalın, su ve rüzgar geçirmez mont giy.")
        öneriler.append("🧤 Kalın eldiven, bere ve atkı kullanmalısın.")
        öneriler.append("👢 Kaymaz tabanlı, yalıtımlı bot tercih et.")
        öneriler.append("🔥 Eldiven içine el ısıtıcı koymak iyi olur.")


    if "yağmur" in weather_desc or "rain" in weather_desc:
        öneriler.append("☔ Yağmur var, su geçirmez ceket ve pantolon giymelisin.")
        öneriler.append("🌂 Şemsiye taşı.")
        öneriler.append("🧥 Suya dayanıklı ayakkabı ya da bot kullan.")
        öneriler.append("💧 Su geçirmez çanta veya kılıf kullanarak eşyalarını koru.")
    elif "kar" in weather_desc or "snow" in weather_desc:
        öneriler.append("❄️ Kar yağışı var, kalın ve yalıtımlı giysiler giy.")
        öneriler.append("🧥 Su geçirmez, kalın mont veya kaban şart.")
        öneriler.append("🧤 Eldiven, bere, kalın atkı tak.")
        öneriler.append("👢 Kaymaz tabanlı kar botu kullan.")
        öneriler.append("⛷️ Eğer dışarıda uzun kalacaksan, termal içlik giyin.")


    if rüzgar >= 15:
        öneriler.append("🌪️ Çok kuvvetli rüzgar var, rüzgar geçirmez, kapüşonlu ve uzun mont giymen çok önemli.")
        öneriler.append("🧢 Kapüşon ya da sıkı bere kullan.")
    elif rüzgar >= 8:
        öneriler.append("💨 Kuvvetli rüzgar, rüzgar kesici ceket ve katmanlı giyim önerilir.")
    elif rüzgar >= 4:
        öneriler.append("🌬️ Hafif rüzgar var, hafif ceket veya hırka giyebilirsin.")

    # Nem kontrolü
    if nem >= 85:
        öneriler.append("💦 Yüksek nem, pamuklu ve nefes alan giysiler tercih et.")
        öneriler.append("👕 Sentetik kumaşlardan kaçın, çünkü terlemeyi artırabilir.")
    elif nem <= 30:
        öneriler.append("🌵 Düşük nem, cildini nemlendirici ile koru.")


    if uv_index is not None:
        if uv_index >= 8:
            öneriler.append("🧴 UV çok yüksek! Güneş kremi yüksek faktörlü olmalı.")
            öneriler.append("🕶️ UV korumalı güneş gözlüğü tak.")
            öneriler.append("🧢 Geniş kenarlı şapka kullan.")
            öneriler.append("⛱️ Öğle saatlerinde mümkünse gölgede kal.")
        elif uv_index >= 6:
            öneriler.append("🧴 UV yüksek, güneş kremi sürmeyi unutma.")
            öneriler.append("🕶️ Güneş gözlüğü takman faydalı.")
        elif uv_index >= 3:
            öneriler.append("🌤️ Orta UV seviyesi, dışarıda dikkatli ol.")


    öneriler.append("🧼 Gün sonunda cildini temizle ve nemlendir.")
    öneriler.append("🧥 Kat kat giyinmek hava değişikliklerine karşı avantaj sağlar.")

    return öneriler
