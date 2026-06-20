import os
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def veri_yukle(dosya_yolu):
    """
    Excel dosyasından geçmiş ve gelecek gerçekleşen verilerini okur.
    """
    if not os.path.exists(dosya_yolu):
        raise FileNotFoundError(f"'{dosya_yolu}' dosyası bulunamadı. Lütfen Excel dosyasının var olduğundan emin olun.")
    
    df_gecmis = pd.read_excel(dosya_yolu, sheet_name='Gecmis_Veriler')
    df_gelecek = pd.read_excel(dosya_yolu, sheet_name='Gelecek_Gerceklesen')
    
    return df_gecmis, df_gelecek

def model_egit_ve_tahmin_et(df_gecmis, tahmin_sayisi=4):
    """
    Geçmiş verilerle Doğrusal Regresyon modeli eğitir ve gelecek dönemler için tahmin üretir.
    """
    # Bağımsız (X) ve bağımlı (y) değişkenleri belirleme
    X_train = df_gecmis[['Sira']]
    y_train = df_gecmis['Deger']
    
    # Model oluşturma ve eğitme
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    # Geçmiş veriler üzerinde tahminler (Eğitim seti performansı için)
    y_pred_train = model.predict(X_train)
    
    # Gelecek dönemlerin sıra numaraları
    son_sira = df_gecmis['Sira'].max()
    gelecek_siralar = pd.DataFrame({'Sira': range(son_sira + 1, son_sira + tahmin_sayisi + 1)})
    
    # Gelecek dönem tahminleri
    gelecek_tahminler = model.predict(gelecek_siralar)
    
    # Model performans metrikleri
    mse = mean_squared_error(y_train, y_pred_train)
    rmse = mse ** 0.5
    r2 = r2_score(y_train, y_pred_train)
    
    return model, y_pred_train, gelecek_siralar, gelecek_tahminler, rmse, r2

def grafik_ciz(df_gecmis, df_gelecek, y_pred_train, gelecek_siralar, gelecek_tahminler, rmse):
    """
    Gerçek değerleri, tahminleri ve hata sapmalarını görselleştirir.
    """
    plt.figure(figsize=(12, 7))
    
    # 1. Geçmiş Gerçek Değerler (Mavi)
    plt.plot(df_gecmis['Sira'], df_gecmis['Deger'], marker='o', color='#1f77b4', linestyle='-', linewidth=2, label='Geçmiş Gerçek Değerler')
    for idx, row in df_gecmis.iterrows():
        plt.text(row['Sira'], row['Deger'] + 2, f"{row['Deger']:.1f}", ha='center', va='bottom', fontsize=9, color='#1f77b4')
    
    # 2. Model Eğilim Çizgisi (Mavi ince çizgi)
    plt.plot(df_gecmis['Sira'], y_pred_train, color='#1f77b4', linestyle=':', alpha=0.7, label='Mevcut Trend')

    # 3. Gelecek Gerçekleşen Değerler (Yeşil)
    plt.plot(df_gelecek['Sira'], df_gelecek['Deger'], marker='s', color='#2ca02c', linestyle='-', linewidth=2, label='Gelecek Gerçekleşen')
    for idx, row in df_gelecek.iterrows():
        plt.text(row['Sira'], row['Deger'] - 5, f"{row['Deger']:.1f}", ha='center', va='top', fontsize=9, color='#2ca02c')

    # 4. Gelecek Tahmin Değerleri (Kırmızı Kesikli Çizgi ve Noktalar)
    # Geçmişin son tahmin noktasından geleceğin tahminlerine uzanan kırmızı kesikli hat
    x_tahmin_tumu = list(df_gecmis['Sira']) + list(gelecek_siralar['Sira'])
    y_tahmin_tumu = list(y_pred_train) + list(gelecek_tahminler)
    plt.plot(x_tahmin_tumu, y_tahmin_tumu, marker='x', color='#d62728', linestyle='--', linewidth=1.5, label='Tahmin Edilen Değerler')
    
    # Tahminlerin yanındaki hata sınırlarını (RMSE) hata çubuğu olarak çizme
    plt.errorbar(gelecek_siralar['Sira'], gelecek_tahminler, yerr=rmse, fmt='none', ecolor='#d62728', elinewidth=1, capsize=3, label='Standart Hata (RMSE)')

    # Tahminlerin etiketlerini yazdırma
    for i, sira in enumerate(gelecek_siralar['Sira']):
        plt.text(sira, gelecek_tahminler[i] + 3, f"{gelecek_tahminler[i]:.1f}", ha='center', va='bottom', fontsize=9, color='#d62728', fontweight='bold')
        
        # Gerçek ve tahmin arasındaki sapmayı dikey çizgi ile gösterme
        gercek_val = df_gelecek.loc[df_gelecek['Sira'] == sira, 'Deger'].values[0]
        plt.vlines(sira, gelecek_tahminler[i], gercek_val, colors='orange', linestyles='dashdot', alpha=0.8)

    # Eksen etiketleri ve başlık
    x_ticks_labels = [f"{row['Yil']} {row['Ceyrek']}" for idx, row in pd.concat([df_gecmis, df_gelecek]).iterrows()]
    x_ticks_positions = list(df_gecmis['Sira']) + list(df_gelecek['Sira'])
    
    plt.xticks(x_ticks_positions, x_ticks_labels, rotation=45, ha='right')
    plt.xlabel('Zaman Dönemi (Yıl / Çeyrek)')
    plt.ylabel('Üretim Değeri')
    plt.title('Üretim Yönetimi Regresyon Analizi ve Gelecek Dönem Tahmin Karşılaştırması')
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.legend(loc='upper left')
    plt.tight_layout()
    
    # Grafik çıktısını göster
    plt.show()

def main():
    excel_dosya = 'veriler.xlsx'
    
    print("Excel dosyasından veriler yükleniyor...")
    try:
        df_gecmis, df_gelecek = veri_yukle(excel_dosya)
    except Exception as e:
        print(f"Hata: {e}")
        return
        
    print("\nGeçmiş Veriler:")
    print(df_gecmis)
    print("\nGelecek Gerçekleşen Veriler:")
    print(df_gelecek)
    
    # Model eğitimi ve tahmin
    model, y_pred_train, gelecek_siralar, gelecek_tahminler, rmse, r2 = model_egit_ve_tahmin_et(df_gecmis)
    
    print("\n--- MODEL SONUÇLARI ---")
    print(f"R² Skoru (Belirlilik Katsayısı): {r2:.4f}")
    print(f"Ortalama Hata (RMSE): {rmse:.4f}")
    
    print("\nGelecek Çeyrek Tahminleri:")
    for i, sira in enumerate(gelecek_siralar['Sira']):
        ceyrek_adi = df_gelecek.loc[df_gelecek['Sira'] == sira, 'Ceyrek'].values[0]
        yil = df_gelecek.loc[df_gelecek['Sira'] == sira, 'Yil'].values[0]
        print(f"{yil} {ceyrek_adi}: {gelecek_tahminler[i]:.2f}")
        
    # Görselleştirme
    print("\nGrafik çiziliyor...")
    grafik_ciz(df_gecmis, df_gelecek, y_pred_train, gelecek_siralar, gelecek_tahminler, rmse)

if __name__ == '__main__':
    main()
