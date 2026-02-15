"""
Example Custom Commands for Discord Bot

Bu dosya, botunuza özel komutlar eklemek için örnek şablonlar içerir.
Bu komutları bot.py dosyasındaki load_commands() metoduna ekleyebilirsiniz.
"""

# ============================================================
# Basit Komut Örnekleri
# ============================================================

# Örnek 1: Basit mesaj gönderme
@self.command(name="greet")
async def greet(ctx, name: str = None):
    """Kullanıcıyı selamlar"""
    self.bot_data.increment_commands()
    
    if name:
        await ctx.send(f"Merhaba {name}! 👋")
    else:
        await ctx.send(f"Merhaba {ctx.author.mention}! 👋")
    
    self.bot_data.add_log(f"Greet command used by {ctx.author}")


# Örnek 2: Rastgele sayı üretme
@self.command(name="roll")
async def roll(ctx, sides: int = 6):
    """Zar atar (varsayılan: 6 yüzlü)"""
    import random
    
    self.bot_data.increment_commands()
    
    if sides < 2:
        await ctx.send("❌ Zar en az 2 yüzlü olmalıdır!")
        return
    
    result = random.randint(1, sides)
    await ctx.send(f"🎲 {sides} yüzlü zar atıldı: **{result}**")
    
    self.bot_data.add_log(f"Roll command used by {ctx.author}: {result}/{sides}")


# Örnek 3: Kullanıcı bilgisi
@self.command(name="userinfo")
async def userinfo(ctx, member: discord.Member = None):
    """Kullanıcı bilgilerini gösterir"""
    self.bot_data.increment_commands()
    
    member = member or ctx.author
    
    embed = discord.Embed(
        title=f"👤 {member.name} Bilgileri",
        color=member.color,
        timestamp=datetime.now()
    )
    
    embed.set_thumbnail(url=member.display_avatar.url)
    embed.add_field(name="ID", value=member.id, inline=True)
    embed.add_field(name="Takma Ad", value=member.display_name, inline=True)
    embed.add_field(name="Bot mu?", value="Evet" if member.bot else "Hayır", inline=True)
    embed.add_field(name="Katılma Tarihi", value=member.joined_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="Hesap Oluşturma", value=member.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="Rol Sayısı", value=len(member.roles) - 1, inline=True)
    
    await ctx.send(embed=embed)
    self.bot_data.add_log(f"Userinfo command used by {ctx.author} for {member}")


# ============================================================
# Moderasyon Komutları
# ============================================================

# Örnek 4: Mesaj temizleme
@self.command(name="clear")
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int = 5):
    """Mesajları temizler (Moderatör yetkisi gerekir)"""
    self.bot_data.increment_commands()
    
    if amount < 1 or amount > 100:
        await ctx.send("❌ 1 ile 100 arasında bir sayı giriniz!")
        return
    
    deleted = await ctx.channel.purge(limit=amount + 1)
    
    msg = await ctx.send(f"✅ {len(deleted) - 1} mesaj silindi!")
    await asyncio.sleep(3)
    await msg.delete()
    
    self.bot_data.add_log(f"Clear command used by {ctx.author}: {len(deleted) - 1} messages")


# Örnek 5: Kick komutu
@self.command(name="kick")
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason: str = "Sebep belirtilmedi"):
    """Kullanıcıyı sunucudan atar (Kick yetkisi gerekir)"""
    self.bot_data.increment_commands()
    
    if member == ctx.author:
        await ctx.send("❌ Kendinizi atamazsınız!")
        return
    
    if member.top_role >= ctx.author.top_role:
        await ctx.send("❌ Bu kullanıcıyı atamazsınız!")
        return
    
    await member.kick(reason=reason)
    await ctx.send(f"✅ {member.mention} sunucudan atıldı. Sebep: {reason}")
    
    self.bot_data.add_log(f"Kick command used by {ctx.author} on {member}: {reason}")


# ============================================================
# Eğlence Komutları
# ============================================================

# Örnek 6: 8ball komutu
@self.command(name="8ball")
async def eightball(ctx, *, question: str):
    """Sihirli 8-ball sorunuza cevap verir"""
    import random
    
    self.bot_data.increment_commands()
    
    responses = [
        "Evet, kesinlikle.",
        "Şüphesiz.",
        "Hiç şüphe yok.",
        "Evet.",
        "Büyük olasılıkla.",
        "Görünüşe göre evet.",
        "Belki.",
        "Şu an söyleyemem.",
        "Tekrar sor.",
        "Daha sonra tekrar sor.",
        "Şu an öngöremiyorum.",
        "Konsantre ol ve tekrar sor.",
        "Pek sanmıyorum.",
        "Hayır.",
        "Kesinlikle hayır.",
        "Görünüşe göre hayır."
    ]
    
    answer = random.choice(responses)
    
    embed = discord.Embed(
        title="🎱 Sihirli 8-Ball",
        color=discord.Color.purple()
    )
    embed.add_field(name="Soru", value=question, inline=False)
    embed.add_field(name="Cevap", value=answer, inline=False)
    
    await ctx.send(embed=embed)
    self.bot_data.add_log(f"8ball command used by {ctx.author}")


# Örnek 7: Coin flip
@self.command(name="coinflip")
async def coinflip(ctx):
    """Yazı-tura atar"""
    import random
    
    self.bot_data.increment_commands()
    
    result = random.choice(["Yazı", "Tura"])
    await ctx.send(f"🪙 Sonuç: **{result}**")
    
    self.bot_data.add_log(f"Coinflip command used by {ctx.author}: {result}")


# ============================================================
# Bilgi Komutları
# ============================================================

# Örnek 8: Sunucu bilgisi
@self.command(name="serverinfo")
async def serverinfo(ctx):
    """Sunucu bilgilerini gösterir"""
    self.bot_data.increment_commands()
    
    guild = ctx.guild
    
    embed = discord.Embed(
        title=f"🏰 {guild.name}",
        color=discord.Color.blue(),
        timestamp=datetime.now()
    )
    
    if guild.icon:
        embed.set_thumbnail(url=guild.icon.url)
    
    embed.add_field(name="Sunucu ID", value=guild.id, inline=True)
    embed.add_field(name="Sahip", value=guild.owner.mention, inline=True)
    embed.add_field(name="Oluşturulma", value=guild.created_at.strftime("%d/%m/%Y"), inline=True)
    embed.add_field(name="Üye Sayısı", value=guild.member_count, inline=True)
    embed.add_field(name="Kanal Sayısı", value=len(guild.channels), inline=True)
    embed.add_field(name="Rol Sayısı", value=len(guild.roles), inline=True)
    
    await ctx.send(embed=embed)
    self.bot_data.add_log(f"Serverinfo command used by {ctx.author}")


# ============================================================
# Utility Komutları
# ============================================================

# Örnek 9: Avatar gösterme
@self.command(name="avatar")
async def avatar(ctx, member: discord.Member = None):
    """Kullanıcının avatarını gösterir"""
    self.bot_data.increment_commands()
    
    member = member or ctx.author
    
    embed = discord.Embed(
        title=f"{member.name}'in Avatarı",
        color=member.color
    )
    embed.set_image(url=member.display_avatar.url)
    
    await ctx.send(embed=embed)
    self.bot_data.add_log(f"Avatar command used by {ctx.author} for {member}")


# Örnek 10: Hesaplama
@self.command(name="calc")
async def calc(ctx, *, expression: str):
    """Basit matematiksel hesaplama yapar"""
    self.bot_data.increment_commands()
    
    try:
        # Güvenlik için sadece sayılar ve operatörlere izin ver
        allowed_chars = "0123456789+-*/()., "
        if not all(c in allowed_chars for c in expression):
            await ctx.send("❌ Geçersiz karakterler! Sadece sayılar ve +, -, *, /, (, ) kullanabilirsiniz.")
            return
        
        result = eval(expression)
        await ctx.send(f"🔢 Sonuç: `{expression} = {result}`")
        
        self.bot_data.add_log(f"Calc command used by {ctx.author}: {expression} = {result}")
    except Exception as e:
        await ctx.send(f"❌ Hesaplama hatası: {str(e)}")


# ============================================================
# Nasıl Kullanılır?
# ============================================================
"""
Bu komutları kullanmak için:

1. bot.py dosyasını açın
2. load_commands() metodunu bulun
3. Yukarıdaki komutlardan istediğinizi kopyalayın
4. load_commands() metodunun içine yapıştırın
5. Gerekli import'ları dosyanın başına ekleyin:
   - from datetime import datetime
   - import random
   - import asyncio

Örnek:
    async def load_commands(self):
        # Mevcut komutlar...
        
        # Yeni komut ekle
        @self.command(name="greet")
        async def greet(ctx, name: str = None):
            self.bot_data.increment_commands()
            if name:
                await ctx.send(f"Merhaba {name}! 👋")
            else:
                await ctx.send(f"Merhaba {ctx.author.mention}! 👋")
            self.bot_data.add_log(f"Greet command used by {ctx.author}")
"""
