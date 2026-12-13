"""Past het door Capacitor gemaakte Android-project aan voor Echo Tower."""
import re, pathlib

root = pathlib.Path("android/app")

# 1. Manifest: altijd rechtop, trillen toestaan
mf = root / "src/main/AndroidManifest.xml"
t = mf.read_text()
if "screenOrientation" not in t:
    t = t.replace('android:launchMode="singleTask"', 'android:launchMode="singleTask"\n            android:screenOrientation="portrait"')
if "VIBRATE" not in t:
    t = t.replace("</manifest>", '    <uses-permission android:name="android.permission.VIBRATE" />\n</manifest>')
mf.write_text(t)

# 2. Kleuren van de statusbalk passend bij het spel
col = root / "src/main/res/values/colors.xml"
if col.exists():
    c = col.read_text()
    c = re.sub(r'(<color name="colorPrimary(Dark)?">)[^<]*', lambda m: m.group(1) + "#2A1A20", c)
    col.write_text(c)

# 3. Ondertekenen van de release (alleen als de sleutel aanwezig is)
bg = root / "build.gradle"
g = bg.read_text()
if "signingConfigs" not in g:
    signing = '''    signingConfigs {
        release {
            if (System.getenv("KS_FILE")) {
                storeFile file(System.getenv("KS_FILE"))
                storePassword System.getenv("KS_PASS")
                keyAlias System.getenv("KEY_ALIAS")
                keyPassword System.getenv("KEY_PASS")
            }
        }
    }
    buildTypes {'''
    g = g.replace("    buildTypes {", signing, 1)
    g = g.replace("    buildTypes {\n        release {", "    buildTypes {\n        release {\n            signingConfig signingConfigs.release", 1)
    g = g.replace("minifyEnabled true", "minifyEnabled false")
bg.write_text(g)
print("Android-project aangepast")
