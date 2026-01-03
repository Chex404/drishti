# Drishti   
**A Real-Time Assistive Vision System for Spatial Awareness**

Drishti is a lightweight, real-time assistive vision prototype that converts visual scenes from a webcam into **directional, multilingual audio cues** to improve spatial awareness for visually impaired users.

The system prioritizes **navigation-relevant objects** and communicates their **relative position and proximity** using simple, non-repetitive audio alerts.

---

## Key Features

- Real-time object detection using **YOLOv5**
- Direction awareness: **left / ahead / right**
- Heuristic proximity estimation (**very close / near / far**)
- Multilingual audio feedback (**English & Hindi**)
- Intelligent suppression of repeated announcements
- Modular, extensible Python codebase
- Runs fully offline after initial model download

---

## Motivation

Visually impaired individuals often lack real-time awareness of nearby obstacles, especially in indoor or unfamiliar environments.

Many existing assistive solutions are:
- Hardware-dependent
- Expensive
- Difficult to customize

**Drishti explores a software-only, accessible approach** to spatial awareness using computer vision and audio feedback, with a focus on clarity and usability rather than overwhelming detail.

---

## Target Users

- Visually impaired users (indoor / semi-controlled environments)
- Students and developers exploring accessibility-focused computer vision
- Researchers prototyping assistive technologies

---

## System Architecture

```mermaid
graph TD
    A[Camera Feed] --> B[YOLOv5 Object Detector]
    B --> C[Object Filtering]
    C --> D[Distance Heuristic]
    D --> E[Proximity Bucketing]
    E --> F[Direction Estimation]
    F --> G[Multilingual Audio Feedback]
```

---

## Project Structure

```yaml
drishti/
├── src/
│   ├── main.py          # Application entry point
│   ├── detector.py      # YOLOv5 inference logic
│   ├── distance.py      # Distance heuristics & bucketing
│   ├── direction.py     # Left / ahead / right logic
│   ├── language.py      # Multilingual labels & phrases
│   └── audio.py         # Text-to-speech & audio playback
├── audio/               # Temporary cache for audio files
├── docs/                # Documentation & diagrams
├── tests/               # Unit tests
├── requirements.txt     # Dependency list
└── README.md            # Project overview
```

---

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/drishti.git
cd drishti
```

### 2. Create and activate a virtual environment
```bash
python -m venv venv 
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the application
```bash
python src/main.py
```

Press q to exit the application

-----

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.