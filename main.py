import os
import asyncio
import signal
import sys
from pathlib import Path

import uvicorn
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Import bot
from bot import DiscordBot

# Configuration
WEB_HOST = os.getenv("WEB_HOST", "0.0.0.0")
WEB_PORT = int(os.getenv("WEB_PORT", "8000"))
DISCORD_BOT_TOKEN = os.getenv("DISCORD_BOT_TOKEN", "")


class BotWebService:
    """Manages both Discord bot and web service"""
    
    def __init__(self):
        self.bot = None
        self.web_server = None
        self.shutdown_event = asyncio.Event()
    
    async def start_bot(self):
        """Start Discord bot"""
        try:
            print("🤖 Starting Discord bot...")
            self.bot = DiscordBot()
            await self.bot.start(DISCORD_BOT_TOKEN)
        except Exception as e:
            print(f"❌ Error starting bot: {e}")
            self.shutdown_event.set()
    
    async def start_web_service(self):
        """Start web service"""
        try:
            print(f"🌐 Starting web service on http://{WEB_HOST}:{WEB_PORT}")
            
            config = uvicorn.Config(
                "web_service:app",
                host=WEB_HOST,
                port=WEB_PORT,
                log_level="info",
                access_log=True
            )
            self.web_server = uvicorn.Server(config)
            await self.web_server.serve()
        except Exception as e:
            print(f"❌ Error starting web service: {e}")
            self.shutdown_event.set()
    
    async def shutdown(self):
        """Shutdown both services"""
        print("\n⚠️ Shutting down services...")
        
        # Close bot
        if self.bot:
            print("🤖 Closing Discord bot...")
            await self.bot.close()
        
        # Stop web server
        if self.web_server:
            print("🌐 Stopping web service...")
            self.web_server.should_exit = True
        
        print("✅ Shutdown complete")
    
    async def run(self):
        """Run both services concurrently"""
        if not DISCORD_BOT_TOKEN:
            print("❌ Error: DISCORD_BOT_TOKEN not found in environment variables")
            print("Please create a .env file with your bot token")
            print("Example: cp .env.example .env")
            return
        
        print("=" * 60)
        print("🚀 Starting Discord Bot with Web Service")
        print("=" * 60)
        print(f"📊 Dashboard: http://localhost:{WEB_PORT}")
        print(f"🔌 API Status: http://localhost:{WEB_PORT}/api/status")
        print(f"📝 API Logs: http://localhost:{WEB_PORT}/api/logs")
        print("=" * 60)
        
        # Setup signal handlers for graceful shutdown
        loop = asyncio.get_event_loop()
        
        def signal_handler():
            self.shutdown_event.set()
        
        for sig in (signal.SIGTERM, signal.SIGINT):
            loop.add_signal_handler(sig, signal_handler)
        
        try:
            # Run both services concurrently
            await asyncio.gather(
                self.start_bot(),
                self.start_web_service(),
                self.wait_for_shutdown()
            )
        except Exception as e:
            print(f"❌ Error: {e}")
        finally:
            await self.shutdown()
    
    async def wait_for_shutdown(self):
        """Wait for shutdown signal"""
        await self.shutdown_event.wait()


async def main():
    """Main entry point"""
    service = BotWebService()
    await service.run()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n⚠️ Received interrupt signal")
        sys.exit(0)
