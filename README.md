# 🚦 Smart Adaptive Traffic Management System

> An AI-powered traffic control system that replaces static timers with real-time, vision-based signal adaptation using YOLOv8.

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![YOLOv8](https://img.shields.io/badge/YOLOv8-Ultralytics-purple?style=flat-square)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green?style=flat-square&logo=opencv)
![License](https://img.shields.io/badge/License-Open%20Source-orange?style=flat-square)

---

## 📖 Overview

Traditional traffic lights operate on fixed timers — they don't care if one lane has 30 vehicles backed up and another is completely empty. This project solves that.

The **Smart Adaptive Traffic Management System** uses a **YOLOv8 Nano** computer vision model to count vehicles waiting in each lane of a 4-way intersection in real time. Based on the live vehicle count, it dynamically calculates how long each lane should receive a green light — eliminating unnecessary wait times and reducing congestion.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 Real-time detection | YOLOv8 Nano detects cars, trucks, buses, and motorcycles per frame |
| 🖥️ Slate Blue Dashboard | Modern Tkinter GUI styled after professional traffic monitoring systems |
| 🚗 4-lane processing | Monitors North, South, East, and West lanes simultaneously |
| ⏱️ Adaptive timing | Green light duration scales dynamically with vehicle backlog |
| ▶️ Interactive controls | Start, Pause, and Exit controls built into the dashboard |
| 🟡 Yellow phase | Automatic 3-second yellow alert between signal rotations |

---

## 📂 Project Structure

```
Smart-Adaptive-Traffic-Management/
│
├── smart_traffic_dashboard.py   # Main application — GUI layout & YOLO tracking logic
├── README.md                    # You are here
├── .gitignore                   # Excludes heavy files (.mp4, .pt) from version control
│
├── north.mp4                    # Traffic feed — North lane
├── south.mp4                    # Traffic feed — South lane
├── east.mp4                     # Traffic feed — East lane
└── west.mp4                     # Traffic feed — West lane
```

> **Note:** Video files and the YOLOv8 model weights (`.pt`) are excluded from the repository via `.gitignore` due to file size. See the [Setup](#-installation--setup) section for instructions.

---

## 🧠 How the Adaptive Logic Works

Instead of a fixed 30-second timer for every lane, this system measures the **actual vehicle backlog** `v` in the active lane at the moment its green phase is about to begin, then assigns a green duration using this model:

$$
G(v) = \begin{cases}
10 \text{ seconds} & \text{if } v \leq 2 \\
20 \text{ seconds} & \text{if } 3 \leq v \leq 10 \\
40 \text{ seconds} & \text{if } 11 \leq v \leq 20 \\
60 \text{ seconds} & \text{if } v > 20
\end{cases}
$$

### Signal Rotation Cycle

```
[North GREEN] → [3s YELLOW] → [South GREEN] → [3s YELLOW] → [East GREEN] → ... (repeats)
```

Each lane's green duration is recalculated fresh at the start of its phase — so if traffic suddenly clears, the next cycle is already shorter.

---

## 🛠️ Tech Stack

| Component | Tool / Library |
|---|---|
| Language | Python 3.10+ |
| Object detection | [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) |
| Video processing | OpenCV (`opencv-python`) |
| GUI framework | Tkinter (Python standard library) |
| Image rendering | Pillow (`PIL`) |

---

## 🚀 Installation & Setup

### Prerequisites

- Python 3.10 or newer
- pip
- A machine with at least 4 GB RAM (8 GB recommended for smooth video processing)
- GPU optional but recommended for faster inference

---

### Step 1 — Clone the repository

```bash
git clone https://github.com/suyashvasudevsingh/Smart-Adaptive-Traffic-Management.git
cd Smart-Adaptive-Traffic-Management
```

### Step 2 — Install dependencies

```bash
pip install ultralytics opencv-python pillow
```

> YOLOv8 nano weights (`yolov8n.pt`) are downloaded automatically by the `ultralytics` library on first run. No manual download needed.

### Step 3 — Add your video files

Place four traffic video files in the **root project directory** with these exact names:

```
north.mp4
south.mp4
east.mp4
west.mp4
```

You can use any traffic footage — dashcam recordings, YouTube traffic videos, or CCTV clips work well. All four files must be present before launching.

### Step 4 — Run the dashboard

```bash
python smart_traffic_dashboard.py
```

The GUI will launch and begin processing all four lanes.

---

## 🖥️ Dashboard Interface

The dashboard is divided into three areas:

**Video Grid (center)**
Four live video panels showing each lane feed with bounding boxes drawn around detected vehicles and a color-coded signal bubble (🟢 / 🟡 / 🔴) overlaid on each stream.

**System Status Panel**
Displays real-time metrics:
- Active lane name
- Current vehicle count in the active lane
- Remaining green signal time (seconds)
- Current phase (Green / Yellow / Red)

**Control Bar**
- `▶ Start` — begins the automated signal controller
- `⏸ Pause` — freezes the controller without closing the app
- `✕ Exit` — cleanly shuts down all video streams and closes the window

---

## 🔮 Planned Enhancements

- [ ] **Emergency vehicle priority** — detect ambulances/fire trucks and instantly grant a green corridor
- [ ] **Speed & incident detection** — flag speeding violations or stopped vehicles using frame-by-frame trajectory analysis
- [ ] **Cloud analytics dashboard** — log hourly traffic density data to visualize congestion patterns over time
- [ ] **Multi-camera IP stream support** — replace local `.mp4` files with live RTSP/HTTP camera URLs
- [ ] **Reinforcement learning controller** — replace the rule-based timing model with a trained RL agent for further optimization

---

## 🤝 Contributing

Contributions are welcome. To contribute:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "Add: your feature description"`
4. Push to the branch: `git push origin feature/your-feature-name`
5. Open a Pull Request

---

## 📄 License

This project is open source. You are free to use, modify, and distribute it with attribution to the original author.

---

## 👤 Author

**Suyash Vasudev Singh**
GitHub: [@suyashvasudevsingh](https://github.com/suyashvasudevsingh)

---

> Built to support smarter, safer, and congestion-free cities through accessible AI. 🚦