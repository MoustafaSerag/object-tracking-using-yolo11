# Object Tracking Using YOLO11

Real-time object tracking using **YOLO11**, **ByteTrack**, and **OpenCV** in Python.

---

## Features

- Real-time object detection
- Multi-object tracking using ByteTrack
- Person and dog tracking
- Bounding box visualization
- Video processing
- Export processed video
- Easy to customize

---

## Tech Stack

- Python
- Ultralytics YOLO11
- ByteTrack
- OpenCV

---

## Project Structure

```text
object-tracking-using-yolo11/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── input/
└── output/
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/MoustafaSerag/object-tracking-using-yolo11.git
```

Go to the project

```bash
cd object-tracking-using-yolo11
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

### Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Usage

Place your input video inside the project directory.

Run:

```bash
python main.py
```

The processed video will be saved as:

```text
output_video.mp4
```

---

## Model

- YOLO11 Large (`yolo11l.pt`)
- ByteTrack

---

## Tracked Classes

- Person
- Dog

---

## Results

The application:

- Detects objects in each frame
- Tracks objects across frames
- Displays bounding boxes
- Saves the processed video

---

## Requirements

- Python 3.10+
- OpenCV
- Ultralytics
- PyTorch

---

## Author

**Moustafa Serag**

GitHub:
https://github.com/MoustafaSerag

---

## License

This project is licensed under the MIT License.
