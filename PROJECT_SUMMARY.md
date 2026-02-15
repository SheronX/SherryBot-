# Discord Bot with Web Service - Proje Özeti

## 📋 Proje Hakkında

Bu proje, **Discord bot** ve **web servisi** entegrasyonu içeren modern bir çözümdür. Referans aldığınız [rolimons](https://github.com/offwipe/rolimons) projesine benzer şekilde, tek bir Python projesi içinde hem Discord bot hem de web dashboard çalışmaktadır.

## 🎯 Temel Özellikler

### Discord Bot Özellikleri
- **Komut Sistemi**: Prefix tabanlı komutlar (`!ping`, `!stats`, `!info`, `!hello`)
- **Event Handling**: Mesaj, sunucu katılma/ayrılma olaylarını dinler
- **Veri Saklama**: JSON tabanlı veri depolama sistemi
- **İstatistik Takibi**: Komut kullanımı, mesaj sayısı, sunucu bilgileri
- **Hata Yönetimi**: Otomatik hata yakalama ve kullanıcıya bilgilendirme
- **Genişletilebilir**: Kolayca yeni komutlar eklenebilir

### Web Service Özellikleri
- **Modern Dashboard**: Responsive ve kullanıcı dostu arayüz
- **RESTful API**: Bot verilerine programatik erişim
- **Real-time Stats**: Anlık bot istatistikleri
- **Log Viewer**: Bot aktivitelerini izleme
- **Server List**: Bağlı sunucuları görüntüleme
- **Auto-refresh**: Otomatik sayfa yenileme

## 📁 Proje Yapısı

```
discord-bot-web/
├── bot.py                          # Discord bot ana dosyası
├── web_service.py                  # FastAPI web servisi
├── main.py                         # Her iki servisi çalıştıran ana dosya
├── requirements.txt                # Python bağımlılıkları
├── .env.example                    # Örnek konfigürasyon
├── .gitignore                      # Git ignore dosyası
├── README.md                       # Detaylı dokümantasyon
├── QUICKSTART.md                   # Hızlı başlangıç rehberi
├── PROJECT_SUMMARY.md              # Bu dosya
├── test_setup.py                   # Kurulum test scripti
├── example_custom_commands.py      # Örnek komut şablonları
├── data/                           # Veri klasörü (otomatik oluşur)
│   └── bot_data.json              # Bot verileri
└── web/                            # Web dosyaları
    ├── templates/
    │   └── dashboard.html         # Dashboard HTML
    └── static/
        └── style.css              # Özel CSS (opsiyonel)
```

## 🛠️ Teknoloji Stack

| Kategori | Teknoloji | Versiyon |
|----------|-----------|----------|
| Bot Framework | discord.py | 2.3.2+ |
| Web Framework | FastAPI | 0.104.1+ |
| Web Server | Uvicorn | 0.24.0+ |
| HTTP Client | aiohttp | 3.9.0+ |
| Template Engine | Jinja2 | 3.1.2+ |
| Config Management | python-dotenv | 1.0.0+ |
| Language | Python | 3.8+ |

## 🚀 Hızlı Başlangıç

### 1. Bağımlılıkları Yükleyin
```bash
pip install -r requirements.txt
```

### 2. Konfigürasyon
```bash
cp .env.example .env
# .env dosyasını düzenleyip DISCORD_BOT_TOKEN ekleyin
```

### 3. Çalıştırın
```bash
python main.py
```

### 4. Erişim
- **Discord**: Botunuzu sunucunuza davet edin ve komutları kullanın
- **Dashboard**: http://localhost:8000
- **API**: http://localhost:8000/api/status

## 📊 API Endpoints

| Endpoint | Method | Açıklama |
|----------|--------|----------|
| `/` | GET | Dashboard ana sayfası |
| `/api/status` | GET | Bot durumu ve tüm veriler |
| `/api/stats` | GET | Bot istatistikleri |
| `/api/logs` | GET | Log kayıtları (limit parametresi ile) |
| `/api/servers` | GET | Bağlı sunucular listesi |
| `/health` | GET | Servis sağlık kontrolü |

## 🎮 Bot Komutları

| Komut | Açıklama | Kullanım |
|-------|----------|----------|
| `!ping` | Bot gecikmesini gösterir | `!ping` |
| `!stats` | Bot istatistiklerini gösterir | `!stats` |
| `!info` | Bot hakkında bilgi verir | `!info` |
| `!hello` | Selamlaşma mesajı gönderir | `!hello` |
| `!help` | Tüm komutları listeler | `!help` |

## 🔧 Özelleştirme

### Yeni Komut Ekleme
`bot.py` dosyasındaki `load_commands()` metoduna yeni komutlar ekleyebilirsiniz. `example_custom_commands.py` dosyasında 10+ örnek komut şablonu bulabilirsiniz.

### Dashboard Özelleştirme
`web/templates/dashboard.html` dosyasını düzenleyerek dashboard görünümünü özelleştirebilirsiniz.

### API Endpoint Ekleme
`web_service.py` dosyasına yeni endpoint'ler ekleyerek API'yi genişletebilirsiniz.

## 📝 Veri Yapısı

Bot verileri `data/bot_data.json` dosyasında saklanır:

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

## 🔒 Güvenlik

- ✅ `.env` dosyası `.gitignore`'a eklenmiştir
- ✅ Bot token'ı environment variable olarak saklanır
- ✅ Veri dosyaları git'e commit edilmez
- ⚠️ Production ortamında API endpoint'lerine authentication ekleyin
- ⚠️ Web servisini public'e açarken `WEB_HOST` ayarını dikkatlice yapılandırın

## 🆚 Referans Proje ile Karşılaştırma

| Özellik | Referans Proje | Bu Proje |
|---------|----------------|----------|
| Bot Framework | discord.py | ✅ discord.py |
| Tek Dosya | ✅ Evet | ❌ Modüler yapı |
| Web Service | ❌ Yok | ✅ FastAPI + Dashboard |
| API Endpoints | ❌ Yok | ✅ RESTful API |
| Dashboard | ❌ Yok | ✅ Modern UI |
| Veri Saklama | JSON | ✅ JSON |
| Dokümantasyon | Minimal | ✅ Kapsamlı |

## 📚 Dokümantasyon

- **README.md**: Kapsamlı kurulum ve kullanım rehberi
- **QUICKSTART.md**: 5 dakikada başlangıç rehberi
- **example_custom_commands.py**: 10+ örnek komut şablonu
- **test_setup.py**: Otomatik kurulum testi

## 🎓 Öğrenme Kaynakları

- [discord.py Dokümantasyonu](https://discordpy.readthedocs.io/)
- [FastAPI Dokümantasyonu](https://fastapi.tiangolo.com/)
- [Discord Developer Portal](https://discord.com/developers/applications)

## 🐛 Sorun Giderme

Yaygın sorunlar ve çözümleri için `QUICKSTART.md` dosyasının "Sorun mu Yaşıyorsunuz?" bölümüne bakın.

## 🚀 Gelecek Geliştirmeler

Projeyi daha da geliştirmek için şu özellikleri ekleyebilirsiniz:

- [ ] Veritabanı entegrasyonu (PostgreSQL, MongoDB)
- [ ] Slash commands desteği
- [ ] Dashboard'da real-time güncellemeler (WebSocket)
- [ ] Kullanıcı authentication sistemi
- [ ] Bot ayarlarını dashboard'dan değiştirme
- [ ] Komut kullanım istatistikleri grafikleri
- [ ] Discord webhook entegrasyonu
- [ ] Docker container desteği
- [ ] Automated testing
- [ ] CI/CD pipeline

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 🙏 Teşekkürler

Referans proje için [offwipe/rolimons](https://github.com/offwipe/rolimons) projesine teşekkürler.

---

**Not**: Bu proje eğitim ve geliştirme amaçlıdır. Production ortamında kullanmadan önce güvenlik ve performans optimizasyonları yapmanız önerilir.
