import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# --- BÖLÜM 1: MATEMATİKSEL MODEL FONKSİYONU ---
def hesapla_binom_call(S0, K, T, r, sigma, N):
    if N <= 0: return 0.0
    dt = T / N
    u = np.exp(sigma * np.sqrt(dt))
    d = 1.0 / u
    p = (np.exp(r * dt) - d) / (u - d)
    
    # Vade sonu fiyatları
    S_T = np.array([S0 * (u**j) * (d**(N - j)) for j in range(N + 1)])
    # Vade sonu opsiyon değerleri (Payoff)
    C_T = np.maximum(S_T - K, 0)
    
    # Geriye dönük indirgeme süreci
    for i in range(N - 1, -1, -1):
        C_T = (p * C_T[1:] + (1 - p) * C_T[:-1]) * np.exp(-r * dt)
    return C_T[0]

# --- BÖLÜM 2: WEB ARAYÜZÜ VE GİRİŞ PANELİ ---
st.set_page_config(page_title="Opsiyon Fiyatlama Projesi", layout="wide")
st.title("📊 Binom Modeli ile Opsiyon Fiyatlama Analizi")
st.sidebar.header("Piyasa ve Model Parametreleri")

# Proje değerlerimizi varsayılan olarak tanımlıyoruz
S0 = st.sidebar.number_input("Başlangıç Fiyatı (S0)", value=5250.0)
K = st.sidebar.number_input("Kullanım Fiyatı (K)", value=5250.0)
T = st.sidebar.number_input("Vade (Yıl)", value=0.5)
r = st.sidebar.number_input("Faiz Oranı (%)", value=5.20) / 100
sigma = st.sidebar.slider("Yıllık Volatilite (sigma)", 0.10, 0.50, 0.1873)
N_secim = st.sidebar.select_slider("Ağaç Adım Sayısı (N)", options=[10, 50, 100, 500, 1000])

# --- BÖLÜM 3: HESAPLAMA SONUÇLARI VE GÖSTERGE PANELİ ---
opsiyon_fiyati = hesapla_binom_call(S0, K, T, r, sigma, N_secim)

sol_panel, sag_panel = st.columns(2)
sol_panel.metric("Hesaplanan Opsiyon Değeri", f"{opsiyon_fiyati:.4f}")
sag_panel.metric("Analiz Edilen Volatilite", f"%{sigma*100:.2f}")

st.divider()

# --- BÖLÜM 4: ANALİZ GRAFİKLERİ ---
tab1, tab2 = st.tabs(["📉 Yakınsama Analizi", "🧪 Hassasiyet (Vega) Analizi"])

with tab1:
    st.write("Modelin adım sayısı arttıkça sonucun nasıl stabilize olduğunu inceliyoruz.")
    n_liste = np.arange(10, 501, 10)
    fiyat_liste = [hesapla_binom_call(S0, K, T, r, sigma, n) for n in n_liste]
    
    fig1 = px.line(x=n_liste, y=fiyat_liste, title="Adım Sayısına Göre Fiyatın Yakınsaması")
    fig1.add_hline(y=opsiyon_fiyati, line_dash="dash", line_color="red", annotation_text="Limit Değer")
    st.plotly_chart(fig1, use_container_width=True)

with tab2:
    st.write("Volatilite değişiminin opsiyon fiyatı üzerindeki etkisini gözlemliyoruz.")
    v_liste = np.linspace(0.10, 0.40, 30)
    v_fiyatlar = [hesapla_binom_call(S0, K, T, r, v, 100) for v in v_liste]
    
    fig2 = px.line(x=v_liste, y=v_fiyatlar, title="Volatiliteye Karşı Opsiyon Hassasiyeti")
    st.plotly_chart(fig2, use_container_width=True)