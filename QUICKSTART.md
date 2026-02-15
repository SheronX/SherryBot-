# Hızlı Başlangıç Rehberi

Bu rehber, Discord botunuzu 5 dakikada çalıştırmanıza yardımcı olacaktır.

## 1. Discord Bot Token Alın

### Adım 1: Discord Developer Portal
1. [Discord Developer Portal](https://discord.com/developers/applications) adresine gidin
2. Sağ üstteki **"New Application"** butonuna tıklayın
3. Botunuza bir isim verin (örn: "My Awesome Bot")
4. **"Create"** butonuna tıklayın

### Adım 2: Bot Oluşturun
1. Sol menüden **"Bot"** sekmesine tıklayın
2. **"Add Bot"** butonuna tıklayın
3. **"Yes, do it!"** ile onaylayın

### Adım 3: Token'ı Alın
1. **"Reset Token"** butonuna tıklayın
2. Token'ı kopyalayın (bu token'ı kimseyle paylaşmayın!)

### Adım 4: Intents'leri Aktif Edin
**Privileged Gateway Intents** bölümünde şu ayarları aktif edin:
- ✅ **Presence Intent**
- ✅ **Server Members Intent**
- ✅ **Message Content Intent**

**"Save Changes"** butonuna tıklayın.

### Adım 5: Bot Davet Linki
1. Sol menüden **"OAuth2"** > **"URL Generator"** sekmesine gidin
2. **SCOPES** bölümünden **"bot"** seçeneğini işaretleyin
3. **BOT PERMISSIONS** bölümünden **"Administrator"** seçeneğini işaretleyin
4. En alttaki URL'yi kopyalayın ve tarayıcınızda açın
5. Botunuzu eklemek istediğiniz sunucuyu seçin ve **"Authorize"** butonuna tıklayın

## 2. Projeyi Yapılandırın

### Adım 1: .env Dosyası Oluşturun
```bash
cp .env.example .env
```

### Adım 2: Token'ı Ekleyin
`.env` dosyasını bir metin editörü ile açın ve `DISCORD_BOT_TOKEN` değerini güncelleyin:

```env
DISCORD_BOT_TOKEN=buraya_token_yapistirin
WEB_HOST=0.0.0.0
WEB_PORT=8000
COMMAND_PREFIX=!
```

## 3. Botu Çalıştırın

### Tek Komutla Başlatma
```bash
python main.py
```

Bu komut hem Discord botunu hem de web dashboard'u başlatır.

## 4. Test Edin

### Discord'da Test Edin
Botunuzu eklediğiniz sunucuya gidin ve şu komutları deneyin:

```
!ping
!info
!stats
!hello
!help
```

### Web Dashboard'u Açın
Tarayıcınızda şu adresi açın:
```
http://localhost:8000
```

Dashboard'da şunları göreceksiniz:
- Bot durumu
- Sunucu sayısı
- Komut kullanım istatistikleri
- Log kayıtları

## 5. API'yi Test Edin

Tarayıcınızda veya Postman/curl ile şu endpoint'leri test edebilirsiniz:

```bash
# Bot durumu
curl http://localhost:8000/api/status

# İstatistikler
curl http://localhost:8000/api/stats

# Loglar
curl http://localhost:8000/api/logs

# Sunucular
curl http://localhost:8000/api/servers

# Health check
curl http://localhost:8000/health
```

## Sorun mu Yaşıyorsunuz?

### Bot başlamıyor
- Token'ın doğru kopyalandığından emin olun (başında/sonunda boşluk olmamalı)
- Discord Developer Portal'da intents'lerin aktif olduğunu kontrol edin

### Komutlara cevap vermiyor
- Message Content Intent'in aktif olduğundan emin olun
- Komut prefix'ini kontrol edin (varsayılan: `!`)

### Web dashboard açılmıyor
- Port 8000'in başka bir uygulama tarafından kullanılmadığından emin olun
- `.env` dosyasında `WEB_PORT` değerini değiştirerek farklı bir port deneyin

## Sonraki Adımlar

✅ Bot çalışıyor mu? Harika! Şimdi şunları yapabilirsiniz:

1. **Yeni komutlar ekleyin**: `bot.py` dosyasındaki `load_commands()` metodunu düzenleyin
2. **Dashboard'u özelleştirin**: `web/templates/dashboard.html` dosyasını düzenleyin
3. **Yeni API endpoint'leri ekleyin**: `web_service.py` dosyasına yeni endpoint'ler ekleyin
4. **README.md'yi okuyun**: Detaylı dokümantasyon için README.md dosyasına göz atın

## Yardım

Daha fazla bilgi için `README.md` dosyasını okuyun veya bir issue açın.

Keyifli kodlamalar! 🚀
