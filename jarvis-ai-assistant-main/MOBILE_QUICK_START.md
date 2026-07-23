# JARVIS Companion Android App - Quick Setup Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites Check

Before starting, ensure you have:

- ✅ JARVIS running on Windows PC
- ✅ Android phone or emulator
- ✅ Same WiFi network for both devices
- ✅ USB cable (for app installation)

---

## Step 1: Start Mobile Server (PC)

### Option A: Quick Start
```bash
cd C:\Users\WELCOME\Desktop\jarvis-ai-assistant-main\jarvis-ai-assistant-main
launch_mobile_server.bat
```

**Expected Output:**
```
=========================================
  JARVIS Mobile Companion Server
=========================================

Finding your PC IP address...
  Server IP: 192.168.1.100
  Use in app: 192.168.1.100:8765

Starting server...

[ Mobile Server running on 0.0.0.0:8765 ]
[ Pairing password shown below ]
```

⚠️ **IMPORTANT:** Copy your **IP address** and **pairing password** from the output!

### Option B: Integrated with JARVIS
Add this to `run.py` to auto-start mobile server:

```python
import subprocess
import threading

def start_mobile_server():
    subprocess.run([python_exe, 'jarvis_mobile_server.py'])

mobile_thread = threading.Thread(target=start_mobile_server, daemon=True)
mobile_thread.start()
```

---

## Step 2: Build Android App

### Option A: Use Pre-built APK (Fastest)
1. Download from: `android_app_flutter/build/app/outputs/flutter-apk/app-release.apk`
2. Skip to **Step 3**

### Option B: Build from Source

**Install Flutter (if needed):**
```bash
# Download from https://flutter.dev/docs/get-started/install
# Add to PATH
flutter doctor
```

**Build APK:**
```bash
cd android_app_flutter
flutter pub get
flutter build apk --release
```

**Output location:**
```
android_app_flutter/build/app/outputs/flutter-apk/app-release.apk
```

---

## Step 3: Install on Android Device

### Via USB Cable (Recommended)

**Connect Phone:**
1. Plug Android phone via USB to PC
2. Enable USB Debugging on phone:
   - Settings → Developer Options → USB Debugging (turn ON)
   - If no Developer Options: Settings → About → Tap Build Number 7 times

**Install App:**
```bash
cd android_app_flutter

# List connected devices
flutter devices

# Install app
flutter install
```

**Via Android Studio:**
1. Open `android_app_flutter` folder in Android Studio
2. Click "Run" button or press Shift+F10
3. Select device/emulator
4. App installs and launches

### Via APK File

**Option 1: Command Line**
```bash
adb install android_app_flutter/build/app/outputs/flutter-apk/app-release.apk
```

**Option 2: Manual Install**
1. Copy APK file to phone (via cloud, email, etc.)
2. Open file manager on phone
3. Tap APK file to install
4. Tap "Install"

---

## Step 4: Pair Your Phone

1. **Open JARVIS Companion app** on phone
2. **Enter Server Address:**
   - Use IP from Step 1 (e.g., `192.168.1.100:8765`)
   
3. **Enter Pairing Password:**
   - Use password from Step 1 console output
   
4. **Tap "Pair with JARVIS"**

✅ **Success:** Chat interface appears

---

## Step 5: Test Communication

### Try These Commands:

**Voice:**
- Tap microphone button
- Speak: "What time is it?"
- Wait for response

**Text:**
- Type in message box: "Turn on the lights"
- Tap send button
- See JARVIS respond

**Voice Response:**
- Tap speaker icon on JARVIS response
- Phone speaks response aloud

---

## Troubleshooting

### "Cannot connect to server"

**Check 1: Same WiFi?**
```bash
# On phone WiFi settings, verify network name
# On PC command line
ipconfig /all
```

**Check 2: Firewall**
- Windows Firewall → Allow Python through
- Or disable firewall temporarily

**Check 3: Server running?**
- Check console output shows "0.0.0.0:8765"
- Try restarting mobile server

**Check 4: Wrong IP?**
- Get correct IP: `ipconfig` on PC
- Format: `192.168.x.x:8765` (include port!)

### "Invalid password"

- Check pairing password from mobile server console
- Ensure you're typing it correctly (case-sensitive)
- If first device, it sets the password
- Reset password: Delete `mobile_pairing.json` and restart

### "App crashes on startup"

```bash
# Check errors
cd android_app_flutter
flutter run -v  # Verbose output

# Or via Logcat in Android Studio
```

### "No microphone input"

- Grant app permission: Settings → Apps → JARVIS Companion → Permissions → Microphone
- Check phone microphone works in other apps

### "Speech response not working"

- Enable TTS: Settings → Accessibility → Text-to-Speech

---

## Performance Tips

### Faster Connection
1. Move closer to router
2. Use 5GHz WiFi if available
3. Reduce background apps on phone

### Smoother Experience
1. Clear app cache: Settings → Apps → JARVIS Companion → Storage → Clear Cache
2. Restart app frequently
3. Keep JARVIS server running on strong PC

### Battery Saving
1. Reduce screen brightness
2. Close app when not in use
3. Disable microphone when idle

---

## Device Limits

### Multiple Devices

**Same Password:**
- All devices use same pairing password
- Can pair up to 10 devices (configurable)

**To Unpair:**
1. Delete from JARVIS: Check `mobile_pairing.json`
2. Remove device ID from paired_devices list
3. Restart mobile server

---

## Firewall Configuration

### Windows Firewall Allow Port 8765

**Via GUI:**
1. Windows Defender Firewall → Advanced Settings
2. Inbound Rules → New Rule
3. Port → TCP → 8765
4. Allow → Next → Name: JARVIS Mobile

**Via PowerShell (Admin):**
```powershell
New-NetFirewallRule -DisplayName "JARVIS Mobile" `
  -Direction Inbound -Action Allow -Protocol TCP -LocalPort 8765
```

---

## Next Features (Coming Soon)

- [ ] Offline mode with local command execution
- [ ] Smart home device integration
- [ ] Custom voice commands
- [ ] Scheduled task execution
- [ ] Message encryption
- [ ] Multiple device sync
- [ ] iOS version

---

## Quick Reference

| Component | Value | Notes |
|-----------|-------|-------|
| Server Port | 8765 | Default WebSocket port |
| Default IP | 192.168.x.x | Your PC's local IP |
| Max Devices | 10 | Configurable in code |
| Auto-Reconnect | Yes | Every 5 seconds |
| Message History | Unlimited | Clear via menu |

---

## Support Resources

1. **Check Logs:**
   - PC: Mobile server console output
   - Phone: Android Studio → Logcat

2. **Test Connection:**
   ```bash
   ping 192.168.x.x  # From phone's PC
   ipconfig          # Find PC IP
   ```

3. **Restart Everything:**
   1. Stop mobile server
   2. Close app on phone
   3. Restart JARVIS
   4. Start mobile server
   5. Open app on phone

---

## Success! 🎉

Your JARVIS Companion is ready!

- 🎤 Control via voice
- 💬 Chat with AI
- 📱 From anywhere on your WiFi
- 🔐 Secure pairing
- ⚡ Real-time responses

**Enjoy! 🚀**

---

For detailed integration with your JARVIS setup, see: [MOBILE_INTEGRATION_GUIDE.md](MOBILE_INTEGRATION_GUIDE.md)
