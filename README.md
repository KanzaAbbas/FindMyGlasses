# 🕶️ GlassTrack – Smart GPS Glasses Tracker

GlassTrack is a Python + ESP32-based GPS tracking system that connects your **glasses** and **mobile**.  
It helps you find your glasses’ live location via Bluetooth or Wi-Fi.

## ⚙️ How It Works
- **ESP32** reads location from a GPS chip.
- Sends data via **Bluetooth** to your mobile/laptop.
- **Python script** on mobile/laptop receives and converts GPS data into a readable address.

## 🧩 Files Included
| File | Description |
|------|--------------|
| `gps_tracker.py` | Runs on ESP32 – reads GPS coordinates |
| `receiver.py` | Runs on mobile/laptop – receives GPS data |
| `location_parser.py` | Converts coordinates into location name |

## 🛠️ Components
- ESP32 board  
- NEO-6M GPS module  
- Bluetooth (built-in on ESP32)  
- Battery (for portability)

## 🚀 How to Run
1. Flash MicroPython on ESP32 and upload `gps_tracker.py`.  
2. Run `receiver.py` on your computer or mobile (Python or Pydroid3).  
3. Optionally, run `location_parser.py` to view address details.  

## 💡 Idea
I built this as part of my **IoT + Python practice** to help locate misplaced glasses easily!

---
⭐ **Made by Kanza Abbas**
