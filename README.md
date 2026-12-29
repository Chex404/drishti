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
- Object detection runs on your own machine; the voice alerts need internet because they use Google Text-to-Speech (gTTS)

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

## Object Selection Strategy

To reduce cognitive and auditory overload, Drishti announces only **navigation-relevant objects** by default (e.g., people, chairs, large obstacles).

This is an intentional design decision that prioritizes:
- Clarity over completeness
- Fewer but meaningful alerts
- Better usability in real-time scenarios

The set of detected objects can be easily extended by modifying a single configuration variable in the code.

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

## Assumptions & Limitations

- Uses a single monocular webcam (no depth sensor)
- Distance estimation is heuristic and intended for **relative proximity awareness**, not precise measurement
- Designed as a **technical exploration and learning prototype**, not a deployable assistive solution
- Performance may vary based on lighting conditions and camera placement
- Not a replacement for mobility aids such as a white cane or guide dog

---

## Future Improvements

- External configuration files for thresholds and object priorities
- Improved depth estimation using monocular depth models
- Mobile or edge-device deployment
- Additional language support
- User studies with accessibility communities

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
git clone https://github.com/Chex404/drishti.git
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

Press `q` to exit the application

-----

## License

This project is licensed under the MIT License. See the `LICENSE` file for more details.

----
----