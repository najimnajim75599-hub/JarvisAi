# JARVIS Companion Flutter App

A companion Android app for JARVIS AI Assistant running on Windows. Control JARVIS via Wi-Fi with voice commands, text chat, and real-time responses.

## Features

✅ **WebSocket Wi-Fi Connection** - Real-time communication with JARVIS over local Wi-Fi
✅ **Voice Commands** - Speak commands using on-device speech recognition
✅ **Text Chat** - Type commands and see responses in real-time
✅ **Device Pairing** - Secure password-protected pairing system
✅ **Auto-Reconnection** - Automatically reconnects when Wi-Fi is available
✅ **Message History** - View all commands and responses
✅ **Voice Feedback** - Text-to-speech responses from JARVIS
✅ **Connection Status** - Visual indicator of connection state

## Prerequisites

- Flutter 3.0+
- Android SDK 21+ (API level 21)
- JARVIS running on Windows with `jarvis_mobile_server.py` active
- Same Wi-Fi network for both devices

## Setup Instructions

### 1. Prerequisites Installation

**Windows (if not already done):**

```bash
# Install Flutter (if not installed)
# Download from https://flutter.dev/docs/get-started/install

# Verify installation
flutter doctor
```

**Android Studio Setup:**

1. Download and install [Android Studio](https://developer.android.com/studio)
2. Open Android Studio → Settings → Plugins → Install Flutter plugin
3. Connect Android device via USB or use Android Emulator
4. Enable USB debugging on device: Settings → Developer Options → USB Debugging

### 2. Clone/Setup Flutter Project

```bash
# Navigate to project directory
cd android_app_flutter

# Get Flutter dependencies
flutter pub get

# Build the app (first time takes longer)
flutter build apk --release
```

### 3. Run the App

**On Physical Device:**

```bash
# Make sure device is connected via USB
flutter devices  # List connected devices

flutter run -d <device_id>  # Replace with your device ID
# Or simply:
flutter run  # If only one device connected
```

**On Emulator:**

```bash
# Open Android Studio → AVD Manager → Select emulator → Launch
# Then run:
flutter run
```

**With Hot Reload (Development):**

```bash
flutter run  # Press 'r' for hot reload, 'R' for hot restart
```

### 4. Build APK for Distribution

```bash
# Debug APK
flutter build apk --debug

# Release APK (optimized)
flutter build apk --release

# Output location: build/app/outputs/flutter-apk/
```

### 5. Configure JARVIS PC Server

On your Windows PC with JARVIS:

```bash
# Start JARVIS with mobile server
python jarvis_mobile_server.py

# Or add to run.py to auto-start:
# from engine.jarvis_mobile_server import app, run_server
# mobile_process = multiprocessing.Process(target=run_server)
# mobile_process.start()
```

The server will run on `0.0.0.0:8765` - find your PC's IP address:

```bash
# Windows
ipconfig  # Look for "IPv4 Address" under WiFi adapter

# Or open command prompt and check
# Usually something like 192.168.x.x
```

### 6. Connect App to JARVIS

1. Open the app on your Android device
2. Enter **JARVIS PC IP Address** (e.g., `192.168.1.100:8765`)
3. Enter **Pairing Password** (shown in JARVIS startup logs)
4. Tap **Pair with JARVIS**

The app will connect and show the chat interface.

## Troubleshooting

### App Won't Connect

- **Check Wi-Fi**: Both devices must be on same network
- **Check Firewall**: Windows Firewall may block port 8765
  - Windows Firewall → Allow an app → Select Python
- **Check PC IP**: Run `ipconfig` and verify IP entered in app
- **Test Connection**: On PC command line:
  ```bash
  ping <phone_ip>  # Verify reachability
  ```

### Port Already in Use

```bash
# Windows - Find process using port 8765
netstat -ano | findstr :8765

# Kill process (replace PID with actual number)
taskkill /PID <PID> /F
```

### Flutter Build Issues

```bash
# Clean and rebuild
flutter clean
flutter pub get
flutter run

# Or run with verbose output to debug
flutter run -v
```

### Speech Recognition Not Working

- Grant microphone permissions when app first runs
- Check: Settings → Apps → JARVIS Companion → Permissions → Microphone
- Ensure device has active internet connection (for cloud STT)

### Pairing Password Errors

- Check JARVIS logs for generated pairing password
- Ensure first device pairing was successful
- All subsequent devices use same password
- To reset: Delete `mobile_pairing.json` on PC and restart JARVIS

## Development

### Project Structure

```
android_app_flutter/
├── lib/
│   ├── main.dart              # App entry point
│   ├── services/
│   │   └── connection_service.dart  # WebSocket & device logic
│   └── screens/
│       ├── pairing_screen.dart      # Device pairing UI
│       └── chat_screen.dart         # Main chat interface
├── android/                   # Android native code
├── ios/                       # iOS native code (future)
├── pubspec.yaml              # Dependencies
└── README.md                 # This file
```

### Key Dependencies

- **web_socket_channel** - WebSocket communication
- **provider** - State management
- **speech_to_text** - Voice recognition
- **flutter_tts** - Text-to-speech
- **connectivity_plus** - Network monitoring

## Architecture

### Communication Flow

```
[Android Device]
      ↓ (Voice/Text Command)
[Flutter WebSocket Client]
      ↓ (JSON Message)
[JARVIS PC:8765]
      ↓ (Process via dual_ai.py)
[Groq/Gemini AI]
      ↓ (Response)
[JARVIS PC:8765]
      ↓ (JSON Response)
[Flutter WebSocket Client]
      ↓ (Display/Speak)
[Android Device]
```

### Message Protocol

**Command Message:**
```json
{
  "type": "command",
  "command": "what is the weather",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

**Voice Message:**
```json
{
  "type": "voice_transcribed",
  "text": "play music",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

**Response Message:**
```json
{
  "type": "response",
  "response": "Playing music from your library"
}
```

## Advanced Configuration

### Change Listening Port

In `jarvis_mobile_server.py`:

```python
if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9000)  # Change from 8765
```

### Enable HTTPS/TLS

```python
# In jarvis_mobile_server.py
import ssl

ssl_context = ssl.SSLContext()
ssl_context.load_cert_chain("cert.pem", "key.pem")

uvicorn.run(app, host="0.0.0.0", port=8765, ssl_context=ssl_context)
```

### Custom Voice Settings

In `chat_screen.dart`:

```dart
await _flutterTts.setLanguage("es-ES");  // Spanish
await _flutterTts.setSpeechRate(0.8);     // Adjust speed
await _flutterTts.setVolume(0.9);         // Adjust volume
```

## Future Enhancements

- [ ] iOS support
- [ ] Offline command execution
- [ ] Custom voice commands
- [ ] Conversation history persistence
- [ ] Multiple device sync
- [ ] Dark/Light theme toggle
- [ ] Scheduled command execution
- [ ] Integration with smart home devices

## License

Same as JARVIS - See LICENSE file

## Support

For issues or questions:
1. Check JARVIS logs: `JARVIS_SETUP.md`
2. Check app logs: Logcat in Android Studio
3. Test connection: `ping <pc_ip>`
4. Review firewall settings

---

**Happy commanding! 🎤**
