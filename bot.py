import os
import asyncio
import json
from datetime import datetime
from typing import Dict, List, Optional
from pathlib import Path

import discord
from discord.ext import commands
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN", "")
COMMAND_PREFIX = os.getenv("COMMAND_PREFIX", "!")
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "bot_data.json"

# Ensure data directory exists
DATA_DIR.mkdir(exist_ok=True)


class BotData:
    """Handles bot data storage and retrieval"""
    
    def __init__(self, file_path: Path):
        self.file_path = file_path
        self.data: Dict = {}
        self.load()
    
    def load(self):
        """Load data from JSON file"""
        if self.file_path.exists():
            try:
                with open(self.file_path, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
            except Exception as e:
                print(f"Error loading data: {e}")
                self.data = {}
        else:
            self.data = {
                "commands_used": 0,
                "messages_seen": 0,
                "servers": [],
                "logs": []
            }
            self.save()
    
    def save(self):
        """Save data to JSON file"""
        try:
            with open(self.file_path, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def increment_commands(self):
        """Increment command counter"""
        self.data["commands_used"] = self.data.get("commands_used", 0) + 1
        self.save()
    
    def increment_messages(self):
        """Increment message counter"""
        self.data["messages_seen"] = self.data.get("messages_seen", 0) + 1
        self.save()
    
    def add_log(self, message: str):
        """Add a log entry"""
        logs = self.data.get("logs", [])
        logs.append({
            "timestamp": datetime.now().isoformat(),
            "message": message
        })
        # Keep only last 100 logs
        self.data["logs"] = logs[-100:]
        self.save()
    
    def update_servers(self, guilds: List):
        """Update server list"""
        self.data["servers"] = [
            {
                "id": str(guild.id),
                "name": guild.name,
                "member_count": guild.member_count
            }
            for guild in guilds
        ]
        self.save()


class DiscordBot(commands.Bot):
    """Custom Discord bot class"""
    
    def __init__(self):
        intents = discord.Intents.default()
        intents.message_content = True
        intents.guilds = True
        intents.members = True
        
        super().__init__(
            command_prefix=COMMAND_PREFIX,
            intents=intents,
            help_command=commands.DefaultHelpCommand()
        )
        
        self.bot_data = BotData(DATA_FILE)
        self.start_time = datetime.now()
    
    async def setup_hook(self):
        """Called when the bot is starting up"""
        print(f"Bot is setting up...")
        await self.load_commands()
    
    async def load_commands(self):
        """Load bot commands"""
        @self.command(name="ping")
        async def ping(ctx):
            """Check bot latency"""
            self.bot_data.increment_commands()
            latency = round(self.latency * 1000)
            await ctx.send(f"🏓 Pong! Latency: {latency}ms")
            self.bot_data.add_log(f"Ping command used by {ctx.author}")
        
        @self.command(name="stats")
        async def stats(ctx):
            """Show bot statistics"""
            self.bot_data.increment_commands()
            
            uptime = datetime.now() - self.start_time
            hours, remainder = divmod(int(uptime.total_seconds()), 3600)
            minutes, seconds = divmod(remainder, 60)
            
            embed = discord.Embed(
                title="📊 Bot İstatistikleri",
                color=discord.Color.blue(),
                timestamp=datetime.now()
            )
            embed.add_field(name="Sunucular", value=len(self.guilds), inline=True)
            embed.add_field(name="Kullanıcılar", value=sum(g.member_count for g in self.guilds), inline=True)
            embed.add_field(name="Uptime", value=f"{hours}s {minutes}d {seconds}sn", inline=True)
            embed.add_field(name="Komut Kullanımı", value=self.bot_data.data.get("commands_used", 0), inline=True)
            embed.add_field(name="Mesaj Sayısı", value=self.bot_data.data.get("messages_seen", 0), inline=True)
            embed.add_field(name="Latency", value=f"{round(self.latency * 1000)}ms", inline=True)
            
            await ctx.send(embed=embed)
            self.bot_data.add_log(f"Stats command used by {ctx.author}")
        
        @self.command(name="info")
        async def info(ctx):
            """Show bot information"""
            self.bot_data.increment_commands()
            
            embed = discord.Embed(
                title="ℹ️ Bot Bilgileri",
                description="Discord bot with web service integration",
                color=discord.Color.green()
            )
            embed.add_field(name="Prefix", value=COMMAND_PREFIX, inline=True)
            embed.add_field(name="Discord.py", value=discord.__version__, inline=True)
            embed.add_field(name="Komutlar", value=f"`{COMMAND_PREFIX}help` ile tüm komutları görebilirsiniz", inline=False)
            
            await ctx.send(embed=embed)
            self.bot_data.add_log(f"Info command used by {ctx.author}")
        
        @self.command(name="hello")
        async def hello(ctx):
            """Say hello"""
            self.bot_data.increment_commands()
            await ctx.send(f"👋 Merhaba {ctx.author.mention}!")
            self.bot_data.add_log(f"Hello command used by {ctx.author}")
    
    async def on_ready(self):
        """Called when the bot is ready"""
        print(f"✅ Bot logged in as {self.user}")
        print(f"📊 Connected to {len(self.guilds)} servers")
        print(f"🔗 Invite link: https://discord.com/api/oauth2/authorize?client_id={self.user.id}&permissions=8&scope=bot")
        
        self.bot_data.update_servers(self.guilds)
        self.bot_data.add_log(f"Bot started successfully")
        
        # Set bot status
        await self.change_presence(
            activity=discord.Activity(
                type=discord.ActivityType.watching,
                name=f"{COMMAND_PREFIX}help"
            )
        )
    
    async def on_message(self, message: discord.Message):
        """Called when a message is received"""
        if message.author.bot:
            return
        
        self.bot_data.increment_messages()
        await self.process_commands(message)
    
    async def on_command_error(self, ctx, error):
        """Called when a command error occurs"""
        if isinstance(error, commands.CommandNotFound):
            await ctx.send(f"❌ Komut bulunamadı. `{COMMAND_PREFIX}help` ile komutları görebilirsiniz.")
        elif isinstance(error, commands.MissingRequiredArgument):
            await ctx.send(f"❌ Eksik parametre. `{COMMAND_PREFIX}help {ctx.command}` ile kullanımı görebilirsiniz.")
        else:
            await ctx.send(f"❌ Bir hata oluştu: {str(error)}")
            print(f"Error: {error}")
        
        self.bot_data.add_log(f"Error: {error}")
    
    async def on_guild_join(self, guild):
        """Called when the bot joins a server"""
        print(f"✅ Joined server: {guild.name}")
        self.bot_data.update_servers(self.guilds)
        self.bot_data.add_log(f"Joined server: {guild.name}")
    
    async def on_guild_remove(self, guild):
        """Called when the bot leaves a server"""
        print(f"❌ Left server: {guild.name}")
        self.bot_data.update_servers(self.guilds)
        self.bot_data.add_log(f"Left server: {guild.name}")


async def main():
    """Main function to run the bot"""
    if not DISCORD_BOT_TOKEN:
        print("❌ Error: DISCORD_BOT_TOKEN not found in environment variables")
        print("Please create a .env file with your bot token")
        return
    
    bot = DiscordBot()
    
    try:
        await bot.start(DISCORD_BOT_TOKEN)
    except KeyboardInterrupt:
        print("\n⚠️ Shutting down bot...")
        await bot.close()
    except Exception as e:
        print(f"❌ Error starting bot: {e}")


if __name__ == "__main__":
    asyncio.run(main())
