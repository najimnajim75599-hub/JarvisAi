# JARVIS Companion - Developer Setup Guide

Complete guide for developers to build, test, and extend the JARVIS Companion Android app.

## Environment Setup

### 1. Install Flutter

**Windows:**

```bash
# Download Flutter SDK
# https://flutter.dev/docs/get-started/install/windows

# Add to PATH
setx PATH "%PATH%;C:\flutter\bin"

# Verify installation
flutter doctor
```

**Expected output:**
```
Flutter (Channel stable)
  • Framework • Engine • Tools
Android toolchain • Xcode • VS Code • Android Studio
```

### 2. Install Android SDK

**Via Android Studio (Recommended):**

1. Download [Android Studio](https://developer.android.com/studio)
2. Run installer with default options
3. Android Studio will install Android SDK automatically

**Via Command Line:**

```bash
# Install Flutter dependencies
flutter pub global activate fvm

# Activate Kotlin support
flutter config --enable-android-plugin-kotlin-migration

# Download SDK
flutter doctor --android-licenses
```

### 3. Setup IDE

**Android Studio:**

```bash
# Open Flutter project in Android Studio
open android_app_flutter
```

Or via command line:
```bash
cd android_app_flutter
open -a "Android Studio" .
```

**VS Code:**

```bash
# Install extensions
# 1. Flutter extension by Dart Code
# 2. Dart extension
# 3. Android Emulator extension

code android_app_flutter
```

### 4. Create Emulator (Optional)

**Android Studio GUI:**
1. Tools → Device Manager
2. Create Virtual Device
3. Select device type (Pixel 4 recommended)
4. Choose Android 11+ API level
5. Start emulator

**Command Line:**

```bash
# List available emulators
emulator -list-avds

# Start emulator
emulator -avd Pixel_4_API_30 &

# List running devices
flutter devices
```

---

## Project Structure

```
android_app_flutter/
├── lib/
│   ├── main.dart                      # App entry point
│   ├── services/
│   │   └── connection_service.dart    # WebSocket logic & state
│   └── screens/
│       ├── pairing_screen.dart        # Device pairing UI
│       ├── chat_screen.dart           # Main chat interface
│       └── settings_screen.dart       # App settings
├── android/
│   ├── app/
│   │   ├── build.gradle               # App build config
│   │   └── src/main/
│   │       ├── AndroidManifest.xml    # App permissions
│   │       └── res/                   # Resources (icons, strings)
│   └── build.gradle                   # Project build config
├── pubspec.yaml                       # Dependencies & config
└── README.md                          # Documentation
```

---

## Development Workflow

### 1. Get Started

```bash
# Clone or navigate to project
cd android_app_flutter

# Install dependencies
flutter pub get

# Run on connected device or emulator
flutter run

# Or with specific device
flutter devices
flutter run -d <device_id>
```

### 2. Hot Reload Development

During `flutter run`, use:

```
r     → Hot reload (preserves state)
R     → Hot restart (full rebuild)
h     → Help menu
q     → Quit
```

### 3. Debug Mode

**Print Debugging:**

```dart
print('Debug message: $variable');
debugPrint('Debug: $value');
```

**View Logs:**

```bash
flutter logs
```

**Android Studio Debugger:**

1. Set breakpoints by clicking line numbers
2. Run with: `flutter run --debug`
3. Press pause button in IDE
4. Step through code

---

## Key Classes & Components

### JarvisConnectionService (State Management)

**Location:** `lib/services/connection_service.dart`

**Responsibilities:**
- WebSocket connection management
- Device pairing
- Message routing
- Auto-reconnection
- Persistence layer

**Usage:**

```dart
// In any widget
final service = context.read<JarvisConnectionService>();

// Send command
service.sendCommand("turn on lights");

// Send voice text
service.sendVoiceText("play music");

// Listen for messages
context.watch<JarvisConnectionService>().messages
```

### Chat Screen (Main UI)

**Location:** `lib/screens/chat_screen.dart`

**Components:**
- Message list display
- Text input field
- Voice recording button
- Send button
- Connection status indicator

**Key Methods:**

```dart
void _startListening()    // Begin voice capture
void _stopListening()     // Stop and process voice
void _sendMessage()       // Send to JARVIS
void _speakResponse()     // Play TTS response
```

### Pairing Screen (Setup UI)

**Location:** `lib/screens/pairing_screen.dart`

**Components:**
- IP address input
- Password input
- Pairing button
- Help instructions
- Error display

---

## Building & Deployment

### Debug Build (Development)

```bash
# Run on device (for testing)
flutter run --debug

# Build debug APK
flutter build apk --debug
```

### Release Build (Distribution)

```bash
# Build optimized APK
flutter build apk --release

# Build App Bundle (for Play Store)
flutter build appbundle --release
```

**Output locations:**
```
build/app/outputs/flutter-apk/app-debug.apk      # Debug
build/app/outputs/flutter-apk/app-release.apk    # Release
build/app/outputs/bundle/release/app-release.aab # App Bundle
```

### Signing for Play Store

Create signing key:

```bash
keytool -genkey -v -keystore jarvis-companion-key.jks \
  -keyalg RSA -keysize 2048 -validity 10000 \
  -alias jarvis-key
```

Configure in `android/app/build.gradle`:

```gradle
signingConfigs {
    release {
        keyAlias "jarvis-key"
        keyPassword System.getenv("KEYSTORE_KEY_PASSWORD")
        storeFile file(System.getenv("KEYSTORE_PATH"))
        storePassword System.getenv("KEYSTORE_PASSWORD")
    }
}
```

Build signed APK:

```bash
KEYSTORE_PATH=jarvis-companion-key.jks \
KEYSTORE_PASSWORD=your-password \
KEYSTORE_KEY_PASSWORD=your-key-password \
flutter build apk --release
```

---

## Customization

### Change App Icon

1. Create icon images (192x192 minimum)
2. Place in `android/app/src/main/res/mipmap-*/`
3. Update `android/app/src/main/AndroidManifest.xml`:

```xml
android:icon="@mipmap/ic_launcher"
```

### Change App Name

**In `pubspec.yaml`:**

```yaml
name: jarvis_companion
description: Your custom description
```

**In `android/app/src/main/AndroidManifest.xml`:**

```xml
android:label="Your Custom Name"
```

### Add Custom Colors

**In `main.dart`:**

```dart
theme: ThemeData(
  colorScheme: ColorScheme.fromSeed(
    seedColor: Colors.purple,  // Change this
    brightness: Brightness.dark,
  ),
)
```

### Add New Screen

1. Create `lib/screens/your_screen.dart`:

```dart
import 'package:flutter/material.dart';

class YourScreen extends StatefulWidget {
  const YourScreen({Key? key}) : super(key: key);

  @override
  State<YourScreen> createState() => _YourScreenState();
}

class _YourScreenState extends State<YourScreen> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Your Screen')),
      body: Center(
        child: Text('Your content here'),
      ),
    );
  }
}
```

2. Navigate in existing screen:

```dart
Navigator.push(
  context,
  MaterialPageRoute(builder: (_) => const YourScreen()),
);
```

---

## Testing

### Unit Tests

Create `test/connection_service_test.dart`:

```dart
import 'package:flutter_test/flutter_test.dart';
import 'package:jarvis_companion/services/connection_service.dart';

void main() {
  test('Message model creation', () {
    final message = Message(text: 'Hello', isUser: true);
    expect(message.text, 'Hello');
    expect(message.isUser, true);
  });
}
```

Run tests:

```bash
flutter test
```

### Widget Tests

Create `test/chat_screen_test.dart`:

```dart
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:jarvis_companion/screens/chat_screen.dart';

void main() {
  testWidgets('Chat screen displays empty state', (WidgetTester tester) async {
    await tester.pumpWidget(const MaterialApp(
      home: JarvisChatScreen(),
    ));
    
    expect(find.text('No messages yet'), findsOneWidget);
  });
}
```

### Manual Testing Checklist

- [ ] App launches without crash
- [ ] Pairing with valid credentials succeeds
- [ ] Pairing with invalid credentials shows error
- [ ] Messages display correctly
- [ ] Voice recording starts/stops
- [ ] Text input sends to JARVIS
- [ ] Responses display in real-time
- [ ] Auto-reconnect works on WiFi loss
- [ ] App restores connection on reopen
- [ ] Settings menu functions
- [ ] Disconnect/Unpair works

---

## Performance Optimization

### Memory Management

```dart
// Limit message history
const MAX_MESSAGES = 100;

if (messages.length > MAX_MESSAGES) {
  messages = messages.sublist(messages.length - MAX_MESSAGES);
}
```

### Network Optimization

```dart
// Disable unnecessary listeners
@override
void dispose() {
  _connectivitySubscription.cancel();
  _channel?.sink.close();
  super.dispose();
}
```

### UI Optimization

```dart
// Use const constructors
const JarvisChatScreen()

// Use RepaintBoundary for complex widgets
RepaintBoundary(child: ExpensiveWidget())

// Use ListView.builder for large lists
ListView.builder(
  itemCount: messages.length,
  itemBuilder: (context, index) => MessageBubble(...),
)
```

---

## Troubleshooting

### Build Failures

**Clean and rebuild:**

```bash
flutter clean
flutter pub get
flutter pub upgrade
flutter run
```

**Android build issues:**

```bash
# Update Gradle
./gradlew wrapper --gradle-version=7.5

# Build with verbose output
flutter build apk -v
```

### Device/Emulator Issues

```bash
# List all devices
flutter devices

# Kill and restart adb
adb kill-server
adb start-server

# Clear app data
adb shell pm clear com.jarvis.companion

# Uninstall app
adb uninstall com.jarvis.companion
```

### WebSocket Connection Issues

Check `jarvis_mobile_server.py`:

```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

Monitor on PC:

```bash
netstat -ano | findstr :8765
```

---

## Version Management

### Update Flutter

```bash
flutter upgrade
flutter pub upgrade
```

### Update Dependencies

```bash
# Check for updates
flutter pub outdated

# Update specific package
flutter pub add package_name

# Update all
flutter pub upgrade
```

---

## Distribution

### Play Store Submission

1. Create Google Play account ($25 one-time fee)
2. Create app on Play Console
3. Prepare screenshots, descriptions
4. Build signed App Bundle: `flutter build appbundle --release`
5. Upload to Play Console
6. Wait for review (1-24 hours)

### Direct APK Distribution

```bash
# Generate APK
flutter build apk --release

# Share: airdrop, email, cloud drive
# Users: Install via Unknown Sources or scanned QR code
```

---

## Resources

- [Flutter Documentation](https://flutter.dev/docs)
- [Provider State Management](https://pub.dev/packages/provider)
- [WebSocket Documentation](https://pub.dev/packages/web_socket_channel)
- [Android Studio](https://developer.android.com/studio)
- [Dart Language Tour](https://dart.dev/guides/language/language-tour)

---

## Support

For development issues:

1. Check Flutter logs: `flutter logs -v`
2. Review Android Logcat: `Logcat` in Android Studio
3. Check JARVIS server logs
4. Enable debug mode in code
5. File issue with error logs

**Happy developing! 🚀**
