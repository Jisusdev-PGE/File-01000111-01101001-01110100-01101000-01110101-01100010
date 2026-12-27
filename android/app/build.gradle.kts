plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.jisusdev.filestudio"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.jisusdev.filestudio"
        minSdk = 23
        targetSdk = 35
        versionCode = 1
        versionName = "1.0.0"
    }
}
