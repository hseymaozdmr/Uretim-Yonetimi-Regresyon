# Üretim Yönetimi Regresyon Tahminleme Projesi

Bu proje, çeyreklik dönem bazındaki üretim verilerini analiz ederek doğrusal regresyon (Linear Regression) yöntemiyle gelecek dönemlere ait üretim miktarlarını tahmin eden ve bu tahminleri gerçekleşen verilerle karşılaştıran bir Python uygulamasıdır.

Proje, verileri dinamik olarak bir Excel dosyasından (`veriler.xlsx`) okur, modeli eğitir, tahmin sonuçlarını hesaplar ve bunları grafiksel olarak raporlar.

## 📂 Proje Yapısı

```text
Üretim Yönetimi/
│
├── veriler.xlsx         # Geçmiş ve gerçekleşen gelecek verilerini barındıran Excel dosyası
├── regresyon.py         # Regresyon modelini eğiten, tahmin yapan ve grafik çizen ana kod
├── requirements.txt     # Projenin çalışması için gereken Python kütüphaneleri
├── README.md            # Proje kullanım kılavuzu (Bu dosya)
└── .gitignore           # Git deposuna dahil edilmemesi gereken geçici dosyalar
```

## 📊 Excel Veri Yapısı (`veriler.xlsx`)

Excel dosyası iki sayfadan (Sheet) oluşmaktadır:
1.  **Gecmis_Veriler:** Modelin eğitilmesinde kullanılan geçmiş yıllara ait verilerdir.
    *   `Yil`: İlgili yıl (örneğin `2024`, `2025`).
    *   `Ceyrek`: Dönem adı (`1.Çeyrek`, `2.Çeyrek` vb.).
    *   `Sira`: Zaman bazlı sıralama indeksi (`1, 2, 3, ...`). Regresyon modelinde bağımsız değişken ($X$) olarak kullanılır.
    *   `Deger`: Gerçekleşen üretim miktarı ($y$).
2.  **Gelecek_Gerceklesen:** Yapılan tahminlerin doğruluğunu kıyaslamak amacıyla geleceğe ait gerçek verileri tutar.
    *   Sütun yapısı `Gecmis_Veriler` ile aynıdır, ancak zaman sıralaması kaldığı yerden devam eder (örneğin geçmiş veri 8'de bittiyse bu sayfa `9, 10, 11, 12` olarak başlar).

## 🚀 Kurulum ve Çalıştırma

### 1. Python Kurulumu
Bilgisayarınızda Python 3.x yüklü olduğundan emin olun.

### 2. Gerekli Kütüphanelerin Yüklenmesi
Terminal veya komut istemcisini (Command Prompt) açıp proje klasörüne gidin ve şu komutu çalıştırarak gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

### 3. Uygulamayı Çalıştırma
Kütüphaneler yüklendikten sonra aşağıdaki komutla analiz programını başlatabilirsiniz:

```bash
python regresyon.py
```

## 📈 Çıktılar

Program çalıştığında:
1.  Konsola geçmiş ve gelecek verilerini yazdırır.
2.  Eğitilen modelin belirlilik katsayısını ($R^2$ skoru) ve standart hatasını (RMSE) gösterir.
3.  Gelecek çeyreklere dair tahmin değerlerini listeler.
4.  Aşağıdaki bileşenleri içeren interaktif bir **Matplotlib** grafik ekranı açar:
    *   **Mavi Çizgi:** Geçmiş yıllardaki gerçek üretim değerleri.
    *   **Mavi Noktalı Çizgi:** Mevcut verilerin doğrusal trend eğilimi.
    *   **Kırmızı Kesikli Çizgi (Tahmin):** Gelecek yıla dair regresyon tahminleri.
    *   **Kırmızı Hata Çubukları (RMSE):** Tahminlerin standart hata aralıkları.
    *   **Yeşil Çizgi:** Gelecek yılın gerçekte olan (gerçekleşen) verileri.
    *   **Turuncu Kesikli Dikey Çizgiler:** Tahmin edilen değer ile gerçekleşen değer arasındaki sapmayı (hata farkını) görselleştirir.

## 🛠️ GitHub'a Yükleme Adımları

Projeyi kendi GitHub hesabınıza yüklemek için aşağıdaki adımları takip edebilirsiniz:

1.  **Git Deposunu Başlatın:**
    ```bash
    git init
    ```
2.  **Dosyaları Hazırlayın:**
    ```bash
    git add .
    ```
3.  **İlk Commit'i Yapın:**
    ```bash
    git commit -m "İlk commit: Excel tabanlı regresyon modeli ve github konfigürasyonları"
    ```
4.  **GitHub Deponuzu Bağlayın ve Yükleyin:**
    GitHub web sitesinde yeni bir boş depo (repository) oluşturun ve oradaki bağlantı adresini kopyalayarak şu komutları çalıştırın:
    ```bash
    git branch -M main
    git remote add origin https://github.com/KULLANICI_ADINIZ/DEPO_ADINIZ.git
    git push -u origin main
    ```
