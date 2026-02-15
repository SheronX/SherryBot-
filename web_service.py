import os
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Optional

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configuration
WEB_HOST = os.getenv("WEB_HOST", "0.0.0.0")
WEB_PORT = int(os.getenv("WEB_PORT", "8000"))
DATA_DIR = Path(__file__).parent / "data"
DATA_FILE = DATA_DIR / "bot_data.json"

# Initialize FastAPI app
app = FastAPI(
    title="Discord Bot Dashboard",
    description="Web dashboard for Discord bot monitoring and control",
    version="1.0.0"
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="web/static"), name="static")
templates = Jinja2Templates(directory="web/templates")


def load_bot_data() -> Dict:
    """Load bot data from JSON file"""
    if DATA_FILE.exists():
        try:
            with open(DATA_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
            return {}
    return {}


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Main dashboard page"""
    bot_data = load_bot_data()
    
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "bot_data": bot_data,
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })


@app.get("/api/status")
async def get_status():
    """Get bot status"""
    bot_data = load_bot_data()
    
    return JSONResponse({
        "status": "online" if bot_data else "offline",
        "timestamp": datetime.now().isoformat(),
        "data": bot_data
    })


@app.get("/api/stats")
async def get_stats():
    """Get bot statistics"""
    bot_data = load_bot_data()
    
    return JSONResponse({
        "commands_used": bot_data.get("commands_used", 0),
        "messages_seen": bot_data.get("messages_seen", 0),
        "servers": bot_data.get("servers", []),
        "server_count": len(bot_data.get("servers", [])),
        "timestamp": datetime.now().isoformat()
    })


@app.get("/api/logs")
async def get_logs(limit: int = 50):
    """Get bot logs"""
    bot_data = load_bot_data()
    logs = bot_data.get("logs", [])
    
    # Return last N logs
    return JSONResponse({
        "logs": logs[-limit:],
        "total": len(logs),
        "timestamp": datetime.now().isoformat()
    })


@app.get("/api/servers")
async def get_servers():
    """Get list of servers"""
    bot_data = load_bot_data()
    
    return JSONResponse({
        "servers": bot_data.get("servers", []),
        "count": len(bot_data.get("servers", [])),
        "timestamp": datetime.now().isoformat()
    })


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse({
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    })


if __name__ == "__main__":
    import uvicorn
    
    print(f"🌐 Starting web service on http://{WEB_HOST}:{WEB_PORT}")
    print(f"📊 Dashboard: http://localhost:{WEB_PORT}")
    print(f"🔌 API: http://localhost:{WEB_PORT}/api/status")
    
    uvicorn.run(
        app,
        host=WEB_HOST,
        port=WEB_PORT,
        log_level="info"
    )
