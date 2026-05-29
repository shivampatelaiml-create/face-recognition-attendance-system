# Face Recognition Attendance System

A real-time attendance marking system using face recognition via webcam. Built with Python, OpenCV, and the `face_recognition` library.

---

## Features

- Real-time face detection and recognition using your webcam
- Automatic attendance marking to a CSV file with date and time
- Duplicate prevention — each person is marked only once per day
- Simple folder-based face registration (just add photos to `Images/`)
- Clean console logs for every action

---

## Project Structure

```
Face-Recognition-Attendance-System/
│
├── Images/              # Place registered face photos here (one per person)
├── attendance.py        # Main script — run this to start the system
├── Attendance.csv       # Auto-generated attendance log (Name, Date, Time)
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
└── .gitignore           # Files to exclude from Git
```

---

## Requirements

- Python 3.7 or higher
- A working webcam
- The following Python libraries (see `requirements.txt`):
  - `opencv-python`
  - `face-recognition`
  - `numpy`

> **Note:** The `face_recognition` library requires `dlib` to be installed, which may need `cmake` and `Visual Studio Build Tools` on Windows. See the [dlib installation guide](https://github.com/davisking/dlib) if you run into issues.

---

## Setup & Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/face-recognition-attendance-system.git
cd face-recognition-attendance-system
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add face photos

Place one clear, front-facing photo of each person inside the `Images/` folder.

- The **filename becomes the person's name** in attendance records.
- Example: `Shivam.jpg` → name recorded as `SHIVAM`

```
Images/
├── Shivam.jpg
├── Rahul.jpg
└── Priya.png
```

### 5. Run the system

```bash
python attendance.py
```

- A webcam window will open.
- When a registered face is detected, attendance is automatically marked.
- Press **`ESC`** to quit.

---

## How It Works

1. **Load Images** — All photos from the `Images/` folder are loaded on startup.
2. **Encode Faces** — Each photo is converted into a unique 128-point face encoding.
3. **Webcam Feed** — Live video is captured and each frame is analyzed for faces.
4. **Face Matching** — Detected faces are compared against known encodings.
5. **Mark Attendance** — On a match, the name, date, and time are saved to `Attendance.csv` (only once per day per person).

---

## Attendance Output

The `Attendance.csv` file is created automatically and stores records like this:

| Name   | Date       | Time     |
|--------|------------|----------|
| SHIVAM | 29-05-2026 | 10:32:15 |
| RAHUL  | 29-05-2026 | 10:33:02 |

---

## Troubleshooting

| Problem | Solution |
|---|---|
| Webcam not opening | Check that your camera is connected and not used by another app |
| `No face detected in image` warning | Use a clear, well-lit, front-facing photo |
| `face_recognition` install fails | Install `cmake` and `dlib` first — see [dlib guide](https://github.com/davisking/dlib) |
| Attendance not marking | Ensure the `Images/` folder is not empty and photos are valid |

---

## Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Webcam capture and image display |
| face_recognition | Face detection and encoding |
| NumPy | Numerical operations for face distance |

---

## License

This project is open source and available under the [MIT License](LICENSE).

---

## Author

**Shivam**  
Built as a beginner-to-intermediate Python project demonstrating real-world face recognition.
