"""
FastAPI WebSocket Server for JARVIS Mobile Companion
Enables Wi-Fi communication between Android app and JARVIS
"""

from fastapi import FastAPI, WebSocket, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import asyncio
import json
import secrets
import hashlib
from datetime import datetime
from typing import Set, Optional
import logging

app = FastAPI(title="JARVIS Mobile Server", version="1.0.0")

# CORS configuration for local network access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Security settings
PAIRING_PASSWORD_HASH = None  # Will be set during initialization
PAIRED_DEVICES: Set[str] = set()
ACTIVE_CONNECTIONS: dict = {}
MAX_DEVICES = 5

# Server configuration
SERVER_NAME = "JARVIS"
SERVER_VERSION = "1.0.0"


class ConnectionManager:
    """Manages WebSocket connections"""
    
    def __init__(self):
        self.active_connections: dict[str, WebSocket] = {}
    
    async def connect(self, device_id: str, websocket: WebSocket):
        await websocket.accept()
        self.active_connections[device_id] = websocket
        logger.info(f"Device connected: {device_id}")
    
    def disconnect(self, device_id: str):
        if device_id in self.active_connections:
            del self.active_connections[device_id]
            logger.info(f"Device disconnected: {device_id}")
    
    async def broadcast(self, message: dict, exclude_device: Optional[str] = None):
        """Broadcast message to all connected devices"""
        disconnected = []
        for device_id, connection in self.active_connections.items():
            if exclude_device and device_id == exclude_device:
                continue
            try:
                await connection.send_json(message)
            except Exception as e:
                logger.error(f"Error sending to {device_id}: {e}")
                disconnected.append(device_id)
        
        for device_id in disconnected:
            self.disconnect(device_id)
    
    async def send_to_device(self, device_id: str, message: dict):
        """Send message to specific device"""
        if device_id in self.active_connections:
            try:
                await self.active_connections[device_id].send_json(message)
            except Exception as e:
                logger.error(f"Error sending to {device_id}: {e}")
                self.disconnect(device_id)


manager = ConnectionManager()


def hash_password(password: str) -> str:
    """Hash password with salt"""
    salt = secrets.token_hex(16)
    pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
    return f"{salt}${pwd_hash.hex()}"


def verify_password(stored_hash: str, password: str) -> bool:
    """Verify password against stored hash"""
    try:
        salt, pwd_hash = stored_hash.split('$')
        pwd_verify = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
        return pwd_verify.hex() == pwd_hash
    except:
        return False


@app.on_event("startup")
async def startup_event():
    """Initialize server on startup"""
    global PAIRING_PASSWORD_HASH
    # Load or create pairing configuration
    try:
        with open('mobile_pairing.json', 'r') as f:
            config = json.load(f)
            PAIRING_PASSWORD_HASH = config.get('password_hash')
            PAIRED_DEVICES.update(config.get('paired_devices', []))
            logger.info(f"Loaded {len(PAIRED_DEVICES)} paired devices")
    except FileNotFoundError:
        logger.info("No pairing configuration found. First pairing will create one.")


async def save_pairing_config():
    """Save pairing configuration to file"""
    config = {
        'password_hash': PAIRING_PASSWORD_HASH,
        'paired_devices': list(PAIRED_DEVICES),
        'last_updated': datetime.now().isoformat()
    }
    with open('mobile_pairing.json', 'w') as f:
        json.dump(config, f, indent=2)


@app.get("/api/status")
async def get_status():
    """Get server status and connection info"""
    return {
        "server": SERVER_NAME,
        "version": SERVER_VERSION,
        "status": "online",
        "timestamp": datetime.now().isoformat(),
        "connected_devices": len(manager.active_connections),
        "paired_devices": len(PAIRED_DEVICES)
    }


@app.post("/api/pair")
async def pair_device(device_id: str, device_name: str, password: str):
    """Pair a new device with password authentication"""
    global PAIRING_PASSWORD_HASH
    
    if len(PAIRED_DEVICES) >= MAX_DEVICES:
        raise HTTPException(status_code=429, detail="Maximum devices reached")
    
    # First device sets the password
    if PAIRING_PASSWORD_HASH is None:
        PAIRING_PASSWORD_HASH = hash_password(password)
        logger.info("Pairing password set")
    else:
        # Verify password for subsequent devices
        if not verify_password(PAIRING_PASSWORD_HASH, password):
            raise HTTPException(status_code=401, detail="Invalid pairing password")
    
    if device_id not in PAIRED_DEVICES:
        PAIRED_DEVICES.add(device_id)
        await save_pairing_config()
        logger.info(f"Device paired: {device_id} ({device_name})")
    
    return {
        "status": "paired",
        "device_id": device_id,
        "server": SERVER_NAME,
        "message": f"Successfully paired with {SERVER_NAME}"
    }


@app.websocket("/ws/{device_id}")
async def websocket_endpoint(websocket: WebSocket, device_id: str):
    """WebSocket endpoint for real-time communication"""
    
    # Check if device is paired
    if device_id not in PAIRED_DEVICES and len(PAIRED_DEVICES) > 0:
        await websocket.close(code=1008, reason="Device not paired")
        return
    
    await manager.connect(device_id, websocket)
    
    try:
        while True:
            data = await websocket.receive_json()
            message_type = data.get("type")
            
            if message_type == "ping":
                await manager.send_to_device(device_id, {
                    "type": "pong",
                    "timestamp": datetime.now().isoformat()
                })
            
            elif message_type == "command":
                # Process command through JARVIS
                command = data.get("command")
                await process_jarvis_command(device_id, command)
            
            elif message_type == "voice_transcribed":
                # Process transcribed voice command
                text = data.get("text")
                await process_jarvis_command(device_id, text)
            
            elif message_type == "chat":
                # Chat message
                message = data.get("message")
                await process_jarvis_command(device_id, message)
            
            else:
                logger.warning(f"Unknown message type: {message_type}")
    
    except Exception as e:
        logger.error(f"WebSocket error for {device_id}: {e}")
    
    finally:
        manager.disconnect(device_id)


async def process_jarvis_command(device_id: str, command: str):
    """Process command through JARVIS and return response"""
    try:
        # Import and execute command through dual_ai
        from engine.dual_ai import dual_ai
        
        response = dual_ai.execute(command)
        
        await manager.send_to_device(device_id, {
            "type": "response",
            "command": command,
            "response": str(response),
            "timestamp": datetime.now().isoformat()
        })
        
        logger.info(f"Processed command from {device_id}: {command[:50]}")
    
    except Exception as e:
        logger.error(f"Error processing command: {e}")
        await manager.send_to_device(device_id, {
            "type": "error",
            "command": command,
            "error": str(e),
            "timestamp": datetime.now().isoformat()
        })


@app.post("/api/command")
async def send_command(device_id: str, command: str):
    """REST API endpoint for sending commands (for testing)"""
    if device_id not in PAIRED_DEVICES and len(PAIRED_DEVICES) > 0:
        raise HTTPException(status_code=401, detail="Device not paired")
    
    await process_jarvis_command(device_id, command)
    
    return {"status": "command_sent", "device_id": device_id}


@app.get("/api/devices")
async def get_paired_devices():
    """Get list of paired devices"""
    return {
        "paired_devices": list(PAIRED_DEVICES),
        "connected_devices": list(manager.active_connections.keys()),
        "max_devices": MAX_DEVICES
    }


@app.post("/api/unpair/{device_id}")
async def unpair_device(device_id: str, password: str):
    """Unpair a device"""
    if PAIRING_PASSWORD_HASH and not verify_password(PAIRING_PASSWORD_HASH, password):
        raise HTTPException(status_code=401, detail="Invalid password")
    
    if device_id in PAIRED_DEVICES:
        PAIRED_DEVICES.remove(device_id)
        await save_pairing_config()
        
        # Disconnect if active
        if device_id in manager.active_connections:
            manager.disconnect(device_id)
        
        logger.info(f"Device unpaired: {device_id}")
    
    return {"status": "unpaired", "device_id": device_id}


@app.get("/")
async def root():
    """Welcome endpoint"""
    return {
        "message": "JARVIS Mobile Server",
        "version": SERVER_VERSION,
        "endpoints": {
            "status": "/api/status",
            "pair": "/api/pair",
            "devices": "/api/devices",
            "websocket": "/ws/{device_id}"
        }
    }


if __name__ == "__main__":
    import uvicorn
    
    # Run on local network (0.0.0.0 to accept connections from other devices)
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8765,
        log_level="info"
    )
