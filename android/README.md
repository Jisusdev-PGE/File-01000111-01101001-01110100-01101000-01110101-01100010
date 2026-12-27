# Android APK

This folder contains the Android WebView wrapper for the deployed Streamlit app.

## Build
The GitHub Actions workflow `.github/workflows/build-android-apk.yml` builds a debug APK on pushes to this folder.

After the workflow completes:
1. Open the repository's **Actions** tab.
2. Open **Build Android APK**.
3. Download the **JisusDev-File-Studio-APK** artifact.
4. Extract the ZIP and install `app-debug.apk` on Android.

The app requires an internet connection because the Python/Streamlit processing runs on the hosted app. The Android WebView supports the system file picker so users can explicitly select files.
