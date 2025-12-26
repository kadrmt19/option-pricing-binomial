# Binom (CRR) Modeli ile Opsiyon Fiyatlama ve Duyarlılık Analizi

Bu çalışma, **S&P 500 (SPX)** endeks verilerini kullanarak Avrupa tipi alım (Call) opsiyonlarının fiyatlanmasını ve bu fiyatların model parametrelerine karşı hassasiyetini analiz etmek amacıyla geliştirilmiştir.

## 🚀 Proje Hakkında
Proje, finansal matematik literatüründe yaygın olarak kullanılan **Cox-Ross-Rubinstein (CRR)** modelini temel alır. Sürekli zamanlı Black-Scholes modelinin ayrık zamanlı bir yaklaşımı olan Binom ağaçları kullanılarak; adım sayısı ($N$) arttıkça sonucun nasıl yakınsadığı interaktif bir arayüz ile sunulmaktadır.

## 🛠️ Teknik Özellikler
* **Dinamik Volatilite:** Tarihsel veriler üzerinden yıllık volatilite ($\sigma$) hesaplaması yapılmaktadır.
* **İnteraktif Dashboard:** Streamlit kütüphanesi ile kullanıcıya fiyat ($S_0$), kullanım fiyatı ($K$), vade ($T$) ve faiz oranı ($r$) gibi parametreleri anlık olarak değiştirme imkanı sunar.
* **Görsel Analizler:** * **Yakınsama:** Binom adım sayısının hassasiyet üzerindeki etkisi.
    * **Vega Analizi:** Volatilite değişiminin opsiyon primi üzerindeki etkisi.

## 📈 Analiz Bulguları
1. **Yakınsama Analizi:** Model, adım sayısı arttıkça (N > 500) teorik Black-Scholes fiyatına stabilize olmaktadır.
2. **Hassasiyet (Vega):** Volatilite artışı, opsiyonun "In-the-money" olma olasılığını artırdığı için opsiyon fiyatıyla doğru orantılı bir ilişki içindedir.

## 💻 Kurulum ve Çalıştırma
```bash
# Kütüphaneleri yükleyin
pip install -r requirements.txt

# Uygulamayı başlatın
streamlit run app.py
