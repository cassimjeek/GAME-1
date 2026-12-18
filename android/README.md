# Endless Ice River - Android app

A native Android app that runs the game full screen. The game itself lives in
`app/src/main/assets/index.html` (the phone version, build 73).

I could not compile this project where I made it (no Android SDK, no internet),
so it has not been built or run yet. Android Studio will tell you quickly if
anything needs a tweak.

## Easiest: get an installable APK without Android Studio (free, no store)

1. Make a free GitHub account and create a new empty repository (private is fine).
2. Upload everything that is inside this `android` folder to the repository
   (the files themselves, including the hidden `.github` folder, not the folder around them).
3. Open the repository's Actions tab, choose "Build APK", press "Run workflow".
4. After about 5 minutes, open the finished run and download `EndlessIceRiver-apk`
   (a zip with `app-debug.apk` inside). Send the APK to your phone and open it, allowing
   "install unknown apps" when asked. The app then sits on your home screen with its icon.

## Or build it yourself (about 10 minutes, free)

1. Install Android Studio from https://developer.android.com/studio (it brings the Android SDK).
2. Open this folder (`android`) in Android Studio. Let it sync; it downloads Gradle and the libraries.
3. Run on a phone: switch on Developer options and USB debugging on the phone, plug it in, press Run.
   Or press Run with an emulator.
4. To get an APK you can send to other phones: Build > Build Bundle(s) / APK(s) > Build APK(s).
   The file ends up in `app/build/outputs/apk/debug/`. Copy it to a phone and open it
   (allow "install unknown apps" when asked).
5. For Google Play: Build > Generate Signed App Bundle / APK > Android App Bundle, create a
   keystore (keep it safe), and upload the .aab in the Play Console (one-time $25 account).

## Play without an internet connection

Run `python3 fetch_offline_assets.py` once (needs internet, only for this step). It packs the 3D engine and
the fonts into the app. The GitHub Actions build does this automatically. After that the whole game runs
offline, and progress is saved on the phone.

## Notes

- Progress is saved inside the app. Use Backup > Save backup file in the game; on Android it goes to your Downloads folder.
- Moving from the web version: in the web version use Backup > Copy backup code, then in the app use Backup > Restore.
- The back button sends the app to the background (the game pauses itself).
- Spoken Portuguese uses the phone's own text-to-speech voices (Settings > System > Languages > Text-to-speech).
- The app id is `com.endlessiceriver.app`; change it in `app/build.gradle` before publishing if you want your own.

## Recorded Portuguese voice (free)
See `tools/VOICE.md` in the zip root. Run `python3 tools/make_audio.py` once, then rebuild the app.
