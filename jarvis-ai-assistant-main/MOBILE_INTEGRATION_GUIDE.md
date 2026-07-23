# JARVIS Mobile Companion - Integration Guide

This guide explains how to integrate the mobile companion server with your existing JARVIS installation.

## Quick Start

### 1. Mobile Server (Python Backend)

The mobile server is already created at: `jarvis_mobile_server.py`

**Start manually:**
```bash
cd c:\Users\WELCOME\Desktop\jarvis-ai-assistant-main\jarvis-ai-assistant-main
python jarvis_mobile_server.py
```

**Auto-start with JARVIS:**

Open `run.py` and add mobile server process:

```python
from engine.jarvis_mobile_server import app, run_server
import multiprocessing

if __name__ == '__main__':
    # ... existing processes ...
    
    # Start mobile companion server
    mobile_process = multiprocessing.Process(
        target=run_server,
        name='MobileServer',
        daemon=True
    )
    mobile_process.start()
    
    # ... rest of startup code ...
```

Or create a dedicated launcher:

**File:** `launch_mobile_server.bat`

```batch
@echo off
cd /d "%~dp0"

REM Find .venv in current or parent directory
if exist ".venv\Scripts\python.exe" (
    set PYTHON_EXE=.venv\Scripts\python.exe
) else if exist "..\venv\Scripts\python.exe" (
    set PYTHON_EXE=..\venv\Scripts\python.exe
) else (
    echo Python virtual environment not found!
    pause
    exit /b 1
)

echo Starting JARVIS Mobile Server...
"%PYTHON_EXE%" jarvis_mobile_server.py

pause
```

### 2. Android App Installation

**Option A: Build from Source**

```bash
# Navigate to Flutter project
cd android_app_flutter

# Get dependencies
flutter pub get

# Build APK
flutter build apk --release

# Output: build/app/outputs/flutter-apk/app-release.apk
```

**Option B: Install APK on Device**

```bash
# Via USB
adb install build/app/outputs/flutter-apk/app-release.apk

# Or via Android Studio
# Open android_app_flutter in Android Studio > Run > Run 'app'
```

## Configuration

### PC IP Address Discovery

Find your PC's IP address for the mobile app:

**Windows Command Prompt:**
```bash
ipconfig
```

Look for IPv4 Address under your active WiFi adapter (usually 192.168.x.x).

### Firewall Configuration

Allow Python/JARVIS through Windows Firewall:

1. Open **Windows Defender Firewall with Advanced Security**
2. Click **Inbound Rules**
3. **New Rule** → **Program** → Browse to `.venv\Scripts\python.exe`
4. Select **Allow the connection** → **Finish**

Or via PowerShell (admin):
```powershell
New-NetFirewallRule -DisplayName "JARVIS Mobile Server" `
  -Direction Inbound -Action Allow -Program "C:\path\to\.venv\Scripts\python.exe" `
  -Protocol TCP -LocalPort 8765
```

### Port Configuration

**Default Port:** 8765

To change port, edit `jarvis_mobile_server.py`:

```python
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)  # Change 8765 → 9000
```

## Device Pairing Flow

### First Device (Sets Password)

1. Open app on first device
2. Enter PC IP: `192.168.x.x:8765`
3. Enter pairing password (creates new: check JARVIS logs for displayed password)
4. Tap **Pair with JARVIS**
5. App connects and shows chat interface

**Pairing Password** displayed in console:
```
[MOBILE] Device pairing enabled with password: abc123def456
```

### Subsequent Devices (Use Same Password)

1. Open app on additional device
2. Enter same PC IP
3. Enter same pairing password from first device
4. Tap **Pair with JARVIS**
5. Device connects to JARVIS

### Password Reset

Delete the pairing file and restart JARVIS:

```bash
# Delete pairing config
del mobile_pairing.json

# Restart jarvis_mobile_server.py or JARVIS
```

## Architecture Overview

```
┌─────────────────────────────────────────┐
│        JARVIS PC (Windows)              │
├─────────────────────────────────────────┤
│  • main.py (Eel UI)                     │
│  • jarvis_mobile_server.py (FastAPI)    │
│    - WebSocket: ws://0.0.0.0:8765       │
│    - REST APIs for pairing              │
│  • engine/dual_ai.py (Command routing)  │
│  • engine/features.py (Execution)       │
└─────────────────────────────────────────┘
         ↕ WiFi (WebSocket)
         
┌─────────────────────────────────────────┐
│     Android Device (Mobile)             │
├─────────────────────────────────────────┤
│  • Flutter App                          │
│    - WebSocket Client                   │
│    - Speech Recognition (STT)           │
│    - Text-to-Speech (TTS)               │
│    - Chat UI                            │
└─────────────────────────────────────────┘
```

## Message Protocol

### Connection Sequence

1. **Pairing** (REST API)
   ```
   POST /api/pair
   {
     "device_id": "uuid",
     "device_name": "My Phone",
     "password": "abc123"
   }
   ```

2. **WebSocket Connection**
   ```
   UPGRADE ws://192.168.x.x:8765/ws/{device_id}
   ```

3. **Ping/Pong** (Heartbeat)
   ```json
   → {"type": "ping", "timestamp": "2024-01-15T10:30:00Z"}
   ← {"type": "pong"}
   ```

### Command Execution

**Voice Command:**
```json
→ {"type": "voice_transcribed", "text": "turn on lights"}
← {"type": "response", "response": "Turning on the lights now"}
```

**Text Command:**
```json
→ {"type": "command", "command": "what time is it"}
← {"type": "response", "response": "It is 3:45 PM"}
```

**Error Response:**
```json
← {"type": "error", "error": "Could not execute command"}
```

## API Endpoints

### Status
```
GET /api/status
Response: {"status": "running", "version": "1.0", "paired_devices": 2}
```

### List Devices
```
GET /api/devices
Response: {
  "connected": [{"device_id": "uuid", "device_name": "Phone"}],
  "paired": [{"device_id": "uuid", "device_name": "Phone"}]
}
```

### Unpair Device
```
POST /api/unpair
Body: {"device_id": "uuid", "password": "abc123"}
Response: {"success": true}
```

## Troubleshooting

### App Can't Connect

1. **Check network connectivity:**
   ```bash
   # On Android device, ping PC
   adb shell ping 192.168.x.x
   ```

2. **Check firewall:**
   ```bash
   # On PC, verify port is listening
   netstat -ano | findstr :8765
   ```

3. **Check server is running:**
   ```bash
   # Check console output for "Uvicorn running on 0.0.0.0:8765"
   ```

4. **Verify IP address:**
   ```bash
   # PC: ipconfig
   # App: Enter exact IP with port (192.168.x.x:8765)
   ```

### Pairing Fails

**Wrong Password:**
- Check JARVIS console for displayed password
- Ensure first device pairing was successful
- Password is case-sensitive

**Device Limit:**
- Default: 10 devices
- Edit `MAX_PAIRED_DEVICES` in `jarvis_mobile_server.py`

### Connection Drops

**Auto-reconnect enabled:**
- App retries every 5 seconds
- Check WiFi connection status
- Verify PC hasn't lost network

**Manual reconnect:**
- App menu → Disconnect → Close app
- Reopen app → Should auto-reconnect

### Performance Issues

**High CPU/Memory:**
- Reduce message history in app
- Clear old messages: App menu → Clear Messages
- Reduce speech recognition frequency

**Slow Response:**
- Check WiFi signal strength
- Reduce AI model complexity in `dual_ai.py`
- Monitor PC resource usage

## Advanced Configuration

### Enable Logging

In `jarvis_mobile_server.py`:

```python
logging.basicConfig(
    level=logging.DEBUG,  # Change to DEBUG
    format='[%(levelname)s] %(message)s'
)
```

### Custom Voice Settings

In `chat_screen.dart`:

```dart
// Change language
await _flutterTts.setLanguage("fr-FR");  // French

// Adjust speed
await _flutterTts.setSpeechRate(0.8);    // Slower

// Adjust pitch
await _flutterTts.setPitch(1.0);         // Higher/lower
```

### Broadcast to Multiple Devices

In `jarvis_mobile_server.py`:

```python
# After command execution
await manager.broadcast({
    "type": "notification",
    "message": "JARVIS Alert: System update complete"
})
```

## Security Considerations

### Current Security

- ✅ Password-protected device pairing
- ✅ PBKDF2-SHA256 password hashing
- ✅ Device ID validation
- ❌ No HTTPS/TLS (local network only)

### Future Security

1. **TLS/SSL Support**
   ```python
   ssl_context = ssl.create_default_context()
   ssl_context.load_cert_chain("cert.pem", "key.pem")
   ```

2. **Token-based Auth**
   ```python
   JWT tokens for session management
   ```

3. **Rate Limiting**
   ```python
   from slowapi import Limiter
   limiter = Limiter(key_func=get_remote_address)
   ```

## Monitoring

### Server Logs

```
[2024-01-15 10:30:45] INFO: Device paired: my-phone (Device ID: uuid)
[2024-01-15 10:31:00] INFO: WebSocket connected: uuid
[2024-01-15 10:31:15] INFO: Command received: turn on lights
[2024-01-15 10:31:16] INFO: Response sent to my-phone
```

### Active Connections

```python
# In jarvis_mobile_server.py
print(f"Active connections: {len(manager.active_connections)}")
print(f"Paired devices: {len(paired_devices)}")
```

## Performance Optimization

### For Multiple Devices

1. **Connection Pooling:**
   - FastAPI handles up to 1000s of WebSocket connections
   - Monitor with: `len(manager.active_connections)`

2. **Message Batching:**
   - Combine multiple commands into single batch
   - Reduces network overhead

3. **Response Compression:**
   - Enable gzip in FastAPI middleware
   - Reduces payload size 80%+

---

## Summary

| Component | Port | Protocol | Status |
|-----------|------|----------|--------|
| Mobile Server | 8765 | WebSocket | ✅ Active |
| REST API | 8765 | HTTP | ✅ Active |
| JARVIS Desktop | (Eel) | HTTP | ✅ Active |
| Android App | - | WebSocket | ✅ Ready |

**Next Steps:**
1. ✅ Mobile server ready (`jarvis_mobile_server.py`)
2. ✅ Android app ready (`android_app_flutter/`)
3. 🚀 Integrate into `run.py` for auto-start
4. 🚀 Build and install Android app
5. 🚀 Pair first device with pairing password

For questions or issues, check:
- JARVIS console logs
- Android Logcat output
- Mobile server terminal output
