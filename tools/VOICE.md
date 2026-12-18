# Free European-Portuguese voice for the Android app

You need: Python 3 and internet on your computer. No account, no key, no cost.
(ffmpeg is optional - if it is installed the clips are about 3x smaller.)

1. Open a terminal in this folder (the one that contains `android` and `tools`).
2. `pip install edge-tts`
3. Test first:  `python3 tools/make_audio.py --limit 50`
   Open `android/app/src/main/assets/audio/` and play a few files. Happy with the voice?
   Want a man's voice? Add `--voice pt-PT-DuarteNeural` (delete the audio folder's files first).
4. Real run:  `python3 tools/make_audio.py`
   About 14,000 clips, roughly 1-2 hours. You can stop it (Ctrl+C) and start it again - it carries on where it stopped.
   Words come first, so a partial run still helps.
5. Build the app again (GitHub Actions or Android Studio, as in android/README.md). The clips are packed into the app.

Expected size: about 40 MB with ffmpeg, about 110 MB without.
Anything without a clip (and the English narrator) still uses the phone's voice.
Only the Android app uses these clips; the web versions keep the phone voice.
