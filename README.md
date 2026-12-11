# 📲 FB4A User-Agent Generator

> Generates a realistic Facebook-Android (`FB4A`) user-agent string — pulling real device properties via `getprop` where available, and falling back to randomized but structurally valid device/carrier/locale data across 20+ phone brands.

---

## 📦 What This Does

Every Facebook Android client sends a structured user-agent header like:

```
[FBAN/FB4A;FBAV/451.0.0.34.108;FBBV/572839104;FBDM/{density=3.0,width=1080,height=2238};
FBLC/en_US;FBRV/0;FBCR/Grameenphone;FBMF/samsung;FBBD/samsung;FBPN/com.facebook.katana;
FBDV/SM-G998B;FBSV/13;FBOP/1;FBCA/arm64-v8a:armeabi-v7a:armeabi;]
```

This script builds that string field-by-field — either reading real values off an Android device (if run inside Termux/ADB shell with `getprop` access) or generating plausible randomized values when no device is present.

---

## 🗂️ Files

```
main.py   — main script
README.md                     — this file
```

---

## ⚙️ Requirements

- Python 3.6+
- No external dependencies (stdlib only: `subprocess`, `random`)
- `getprop` works only on actual Android (Termux) — on desktop it silently falls back to randomized data

---

## 🚀 Usage

```bash
python main.py
```

Running the file prints one generated user-agent string directly (instantiating `UsrAGnt()` triggers generation in `__init__`).

```python
from main import UsrAGnt
UsrAGnt()   # prints a fresh UA string
```

---

## 🧩 UA Field Breakdown

| Field | Meaning | Source |
|-------|---------|--------|
| `FBAN` | App name | Fixed: `FB4A` |
| `FBAV` | App version | Randomized `major.minor.patch.build` |
| `FBBV` | Build version (internal) | Random 9-digit int |
| `FBDM` | Display metrics | `density`, `width`, `height` — randomized realistic combo |
| `FBLC` | Locale | `getprop persist.sys.locale` → fallback random locale |
| `FBRV` | Release channel version | `0` or random int |
| `FBCR` | Carrier name | `getprop gsm.operator.alpha` → fallback BD carriers |
| `FBMF` | Manufacturer | Device profile (see below) |
| `FBBD` | Brand | Device profile |
| `FBPN` | Package name | Fixed: `com.facebook.katana` |
| `FBDV` | Device model | Device profile |
| `FBSV` | Android (SDK) version | `getprop ro.build.version.release` → fallback random |
| `FBOP` | Op flag | Fixed: `1` |
| `FBCA` | CPU ABI list | `getprop ro.product.cpu.abilist` → fallback arch string |

---

## 📱 Device Profile System

The generator has **20 brand methods** (`samsung()`, `vivo()`, `redmi()`, `poco()`, `google()`, `oneplus()`, etc.), each returning `(manufacturer, brand, model)` from a curated real-model list.

`UserXngt()` currently defaults to `self.samsung()` — swap this line to call any other brand method:

```python
fbmf, fbbd, fbdv = self.samsung()   # change to self.redmi(), self.google(), etc.
```

Supported brands:
```
Samsung · Vivo · Realme · Huawei · Nokia · Sony · OPPO · Infinix
OnePlus · Google · Tecno · Lava · Itel · Redmi · POCO · Asus
Motorola · LG · Wiko · Amazon · Honor
```

---

## 🔄 Fallback Logic

Every `getprop` call is wrapped in try/except — if the property is empty, missing, or the script isn't running on Android at all, each field falls back independently:

```
sim()        → empty/unknown operator  → random BD carrier (GP/Robi/BL/Teletalk/Airtel)
buildvers()  → no ro.build.id          → random build ID pattern + version
vrsion()     → no release prop         → random int 9–15
arctecure()  → no abilist               → random ARM64 ABI string
local()      → no locale prop           → random locale from 18 common locales
```

This means the script **always produces a valid-looking UA**, whether run on a real device or a plain Linux/Windows machine.

---

## 🏗️ Code Structure

```
UsrAGnt
├── getprop(prop)        # wraps `getprop <key>` shell call, returns "" on failure
├── sim()                # carrier detection + BD fallback list
├── buildvers()          # build ID randomization (preserves real prefix if present)
├── vrsion()             # Android version
├── arctecure()          # CPU ABI list
├── local()               # locale string
├── <brand>()  × 20       # each returns (manufacturer, brand, model)
└── UserXngt()           # assembles the final FBAN/... string
```

---

## ⚠️ Notes

- `buildvers()` logic: if a real `ro.build.id` exists (e.g. `TP1A.220624.014`), it keeps the format but randomizes the middle segment — produces a plausible-but-different build ID rather than leaking the real one
- Default carrier fallback list is Bangladesh-specific (`Grameenphone`, `Robi`, `Banglalink`, `Teletalk`, `Airtel`) — edit `default_sims` in `sim()` for other regions
- `UserXngt()` hardcodes `self.samsung()` as the active brand — this is the one line to edit for different device identity per run

---

## 📚 Related Reading

- [Facebook4Android UA format reference (community reverse-engineering notes)](https://github.com/topics/fb4a)
- [Android `getprop` / build properties reference](https://source.android.com/docs/core/architecture/configuration/add-system-properties)
- [User-Agent spoofing & detection (OWASP)](https://owasp.org/www-community/attacks/Content_Spoofing)

---

*Map the device. Chart the string.*
