# Discord Bot with Web Service

Discord bot ve web servisi entegrasyonu içeren modern bir proje. Bot komutlarını kullanabilir, web dashboard üzerinden bot durumunu izleyebilir ve API endpoint'leri ile bot verilerine erişebilirsiniz.

## Özellikler

### Discord Bot
- **Komut Sistemi**: Prefix tabanlı komutlar (`!ping`, `!stats`, `!info`, vb.)
- **Event Handling**: Mesaj, sunucu katılma/ayrılma olayları
- **Veri Saklama**: JSON tabanlı veri depolama sistemi
- **Hata Yönetimi**: Otomatik hata yakalama ve kullanıcıya bilgilendirme
- **İstatistik Takibi**: Komut kullanımı, mesaj sayısı, sunucu bilgileri

### Web Service
- **Dashboard**: Modern ve responsive web arayüzü
- **API Endpoints**: RESTful API ile bot verilerine erişim
- **Real-time Stats**: Anlık bot istatistikleri
- **Log Viewer**: Bot log kayıtlarını görüntüleme
- **Server List**: Bağlı sunucuları listeleme

## Kurulum

### 1. Gereksinimler

Python 3.8 veya üzeri gereklidir.

### 2. Bağımlılıkları Yükleyin

```bash
pip install -r requirements.txt
```

### 3. Discord Bot Token Alın

1. [Discord Developer Portal](https://discord.com/developers/applications) adresine gidin
2. "New Application" butonuna tıklayın
3. Uygulamanıza bir isim verin
4. Sol menüden "Bot" sekmesine gidin
5. "Add Bot" butonuna tıklayın
6. "Reset Token" butonuna tıklayarak token'ınızı alın
7. **Privileged Gateway Intents** bölümünden şu ayarları aktif edin:
   - Presence Intent
   - Server Members Intent
   - Message Content Intent

### 4. Konfigürasyon

`.env.example` dosyasını `.env` olarak kopyalayın:

```bash
cp .env.example .env
```

`.env` dosyasını düzenleyin ve bot token'ınızı ekleyin:

```env
DISCORD_BOT_TOKEN=your_discord_bot_token_here
WEB_HOST=0.0.0.0
WEB_PORT=8000
COMMAND_PREFIX=!
```

### 5. Botu Sunucunuza Davet Edin

Bot çalıştıktan sonra terminalde görünen davet linkini kullanarak botunuzu sunucunuza ekleyin.

Veya manuel olarak link oluşturun:
```
https://discord.com/api/oauth2/authorize?client_id=YOUR_CLIENT_ID&permissions=8&scope=bot
```

`YOUR_CLIENT_ID` yerine Discord Developer Portal'dan aldığınız Client ID'yi yazın.

## Kullanım

### Hem Bot Hem Web Servisini Çalıştırma (Önerilen)

```bash
python main.py
```

Bu komut hem Discord botunu hem de web servisini aynı anda başlatır.

### Sadece Discord Botunu Çalıştırma

```bash
python bot.py
```

### Sadece Web Servisini Çalıştırma

```bash
python web_service.py
```

## Bot Komutları

| Komut | Açıklama |
|-------|----------|
| `!ping` | Bot gecikmesini gösterir |
| `!stats` | Bot istatistiklerini gösterir |
| `!info` | Bot hakkında bilgi verir |
| `!hello` | Selamlaşma mesajı gönderir |
| `!help` | Tüm komutları listeler |

## Web Dashboard

Bot çalıştıktan sonra web dashboard'a şu adresten erişebilirsiniz:

```
http://localhost:8000
```

Dashboard şunları gösterir:
- Bot durumu (online/offline)
- Sunucu sayısı
- Komut kullanım istatistikleri
- Mesaj sayısı
- Bağlı sunucular listesi
- Son log kayıtları

## API Endpoints

### GET /api/status
Bot durumunu ve tüm verileri döndürür.

**Örnek Response:**
```json
{
  "status": "online",
  "timestamp": "2026-02-15T10:30:00",
  "data": {
    "commands_used": 42,
    "messages_seen": 156,
    "servers": [...]
  }
}
```

### GET /api/stats
Bot istatistiklerini döndürür.

**Örnek Response:**
```json
{
  "commands_used": 42,
  "messages_seen": 156,
  "servers": [...],
  "server_count": 3,
  "timestamp": "2026-02-15T10:30:00"
}
```

### GET /api/logs?limit=50
Bot log kayıtlarını döndürür.

**Parametreler:**
- `limit` (optional): Döndürülecek maksimum log sayısı (varsayılan: 50)

**Örnek Response:**
```json
{
  "logs": [
    {
      "timestamp": "2026-02-15T10:30:00",
      "message": "Bot started successfully"
    }
  ],
  "total": 10,
  "timestamp": "2026-02-15T10:30:00"
}
```

### GET /api/servers
Bağlı sunucuları listeler.

**Örnek Response:**
```json
{
  "servers": [
    {
      "id": "123456789",
      "name": "My Server",
      "member_count": 100
    }
  ],
  "count": 1,
  "timestamp": "2026-02-15T10:30:00"
}
```

### GET /health
Servis sağlık kontrolü.

**Örnek Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-02-15T10:30:00"
}
```

## Proje Yapısı

```
discord-bot-web/
├── bot.py                  # Discord bot ana dosyası
├── web_service.py          # FastAPI web servisi
├── main.py                 # Her iki servisi çalıştıran ana dosya
├── requirements.txt        # Python bağımlılıkları
├── .env.example           # Örnek konfigürasyon dosyası
├── .env                   # Konfigürasyon dosyası (oluşturulmalı)
├── README.md              # Bu dosya
├── data/                  # Veri klasörü
│   └── bot_data.json     # Bot verileri (otomatik oluşturulur)
└── web/                   # Web dosyaları
    ├── templates/         # HTML şablonları
    │   └── dashboard.html
    └── static/           # Statik dosyalar (CSS, JS, resimler)
```

## Veri Saklama

Bot verileri `data/bot_data.json` dosyasında saklanır. Bu dosya otomatik olarak oluşturulur ve şu bilgileri içerir:

```json
{
  "commands_used": 0,
  "messages_seen": 0,
  "servers": [
    {
      "id": "123456789",
      "name": "Server Name",
      "member_count": 100
    }
  ],
  "logs": [
    {
      "timestamp": "2026-02-15T10:30:00",
      "message": "Bot started successfully"
    }
  ]
}
```

## Özelleştirme

### Yeni Komut Ekleme

`bot.py` dosyasındaki `load_commands()` metoduna yeni komutlar ekleyebilirsiniz:

```python
@self.command(name="mycommand")
async def mycommand(ctx):
    """My custom command"""
    self.bot_data.increment_commands()
    await ctx.send("Hello from my command!")
    self.bot_data.add_log(f"My command used by {ctx.author}")
```

### Web Dashboard Özelleştirme

`web/templates/dashboard.html` dosyasını düzenleyerek dashboard görünümünü özelleştirebilirsiniz.

### Yeni API Endpoint Ekleme

`web_service.py` dosyasına yeni endpoint'ler ekleyebilirsiniz:

```python
@app.get("/api/myendpoint")
async def my_endpoint():
    return JSONResponse({"message": "Hello from my endpoint!"})
```

## Sorun Giderme

### Bot başlamıyor
- `.env` dosyasında `DISCORD_BOT_TOKEN` değerinin doğru olduğundan emin olun
- Discord Developer Portal'da bot intents'lerinin aktif olduğunu kontrol edin

### Web servisi erişilemiyor
- Port 8000'in başka bir uygulama tarafından kullanılmadığından emin olun
- `.env` dosyasında `WEB_PORT` değerini değiştirerek farklı bir port kullanabilirsiniz

### Bot komutlara cevap vermiyor
- Message Content Intent'in Discord Developer Portal'da aktif olduğundan emin olun
- Komut prefix'inin doğru olduğunu kontrol edin (varsayılan: `!`)

## Güvenlik Notları

- `.env` dosyasını asla paylaşmayın veya git'e commit etmeyin
- Bot token'ınızı güvenli tutun
- Production ortamında `WEB_HOST` değerini uygun şekilde ayarlayın
- API endpoint'lerine gerekirse authentication ekleyin

## Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## Katkıda Bulunma

Pull request'ler kabul edilir. Büyük değişiklikler için lütfen önce bir issue açarak ne değiştirmek istediğinizi tartışın.

## Destek

Sorularınız veya sorunlarınız için issue açabilirsiniz.
