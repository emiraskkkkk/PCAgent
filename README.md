# PCAgent

PCAgent, doğal dil ile bilgisayarın sistem kaynaklarını analiz etmeyi
sağlayan MCP (Model Context Protocol) tabanlı bir yapay zekâ ajanıdır.

Kullanıcının isteğini değerlendirerek uygun araçları seçer, sistem
verilerini toplar ve elde ettiği sonuçlara göre yeni kararlar alarak
kullanıcıya açıklamalar ve öneriler sunar.

## Özellikler

- CPU ve RAM kullanım analizi
- Disk kapasitesi ve doluluk analizi
- En fazla işlemci ve bellek tüketen işlemlerin tespiti
- Büyük dosya ve klasörlerin belirlenmesi
- Sistem bilgilerinin görüntülenmesi
- Dinamik araç seçimi
- Çok adımlı görev yönetimi
- Türkçe doğal dil desteği

## Kullanılan Teknolojiler

- Python 3.14
- Google Gemini 3.1 Flash-Lite
- MCP Python SDK
- Google Gen AI SDK
- psutil
- Pydantic
- python-dotenv

## Sistem Mimarisi

PCAgent, MCP Client ve MCP Server arasındaki iletişimi
STDIO üzerinden gerçekleştirir.

MCP Client, sunucuda kayıtlı araçları keşfeder ve araç
tanımlarını Gemini modeline iletir. Model, kullanıcı isteğine
göre gerekli araçları belirler. Araçlardan elde edilen sonuçlar
tekrar modele gönderilir. Görev tamamlanana kadar bu işlem
döngüsü devam edebilir.

## MCP Araçları

| Araç | Açıklama |
|---|---|
| get_cpu_usage | CPU kullanım bilgilerini getirir. |
| get_ram_usage | Bellek kullanım bilgilerini getirir. |
| get_disk_usage | Disk kapasitesini ve doluluk oranını getirir. |
| get_top_cpu_processes | En fazla CPU tüketen işlemleri listeler. |
| get_top_ram_processes | En fazla RAM tüketen işlemleri listeler. |
| find_large_files | Belirtilen klasördeki en büyük dosyaları bulur. |
| find_large_folders | Belirtilen klasördeki en büyük alt klasörleri bulur. |
| get_system_info | İşletim sistemi ve temel donanım bilgilerini getirir. |

## Kurulum

Proje Windows 11 ve Python 3.14.2 ortamında geliştirilmiştir.

### 1. Projeyi indirin

```powershell
git clone https://github.com/emiraskkkkk/PCAgent.git
cd PCAgent
```

Alternatif olarak ZIP dosyasını çıkarıp proje dizininde
terminal açabilirsiniz.

### 2. Sanal ortam oluşturun

```powershell
python -m venv .venv
```

### 3. Bağımlılıkları yükleyin

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 4. Gemini API anahtarını yapılandırın

Google AI Studio üzerinden bir Gemini API anahtarı oluşturun.

https://aistudio.google.com/apikey

Proje ana dizininde `.env.example` dosyasını `.env`
adıyla kopyalayın.

```powershell
Copy-Item .env.example .env
```

`.env` dosyasına kendi API anahtarınızı girin.

```env
GEMINI_API_KEY=your_api_key_here
```

## Çalıştırma

```powershell
.\.venv\Scripts\python.exe main.py
```

MCP Server uygulama tarafından otomatik olarak başlatılır.

Programdan çıkmak için `exit` yazabilirsiniz.

## Örnek Kullanım

- Bilgisayarım neden yavaş?
- RAM kullanımım ne kadar?
- En fazla CPU tüketen 3 işlemi göster.
- Diskimde ne kadar boş alan var?
- Önce RAM kullanımımı kontrol et. Kullanım %30'un
  üzerindeyse en fazla RAM tüketen 3 işlemi araştır.
- İşlemci ile RAM arasındaki fark nedir?

## Sınırlılıklar ve Gizlilik

- Gemini API kullanımı için internet bağlantısı gereklidir.
- API kullanım limitleri ve servis yoğunluğu uygulamanın
  çalışmasını etkileyebilir.
- Sistem ölçümleri anlık durumu yansıtır.
- Büyük klasörlerin taranması zaman alabilir.
- Erişim izni bulunmayan dosyalar atlanabilir.
- Uygulama dosya silmez, işlemleri sonlandırmaz ve sistem
  ayarlarını değiştirmez.
- Dosya tarama sonuçlarındaki dosya ve klasör isimleri
  ile yolları modele gönderilmeden önce kaldırılır.
- Kullanıcı mesajları, sistem ölçümleri ve işlem bilgileri
  analiz amacıyla Gemini API'ye iletilebilir.
- API anahtarı kaynak kod içerisinde paylaşılmamalıdır.

## Geliştirici

Muhammed Emir Aşık
Öğrenci No: 230609016

İstanbul Sağlık ve Teknoloji Üniversitesi
Yazılım Mühendisliği

BYM452 – Doğal Dil İşleme