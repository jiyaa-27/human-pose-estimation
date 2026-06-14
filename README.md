# Human Pose Estimation System (Beginner Project)

A beginner-friendly **Human Pose Estimation** system built with **Python**, **OpenCV**, and **MediaPipe**.
It detects 33 body landmarks (shoulders, elbows, wrists, hips, knees, ankles, etc.) and draws the
skeleton on top of an image or a live webcam feed.

## Demo

| Input | Output |
|-------|--------|
| Photo of a person | Same photo with skeleton/landmarks overlaid |
| Webcam feed | Live video with real-time pose tracking |

## Features

- Detects **33 body landmarks** using MediaPipe's pre-trained BlazePose model
- Works on **static images** or **live webcam video**
- Draws the full skeleton (connections between joints) on the output
- Prints sample landmark coordinates (x, y, z, visibility) to the console
- Simple command-line interface — no training required

## Project Structure

```
human-pose-estimation/
├── pose_estimation.py     # Main script (image + webcam modes)
├── requirements.txt        # Python dependencies
├── images/                  # Put your test images here
├── outputs/                 # Annotated output images are saved here
├── README.md
└── LICENSE
```

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/human-pose-estimation.git
   cd human-pose-estimation
   ```

2. (Recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

> **Note:** `requirements.txt` pins `mediapipe==0.10.14`. Newer MediaPipe versions (0.10.30+)
> removed the simple `mediapipe.solutions.pose` API used in this project in favor of a
> Tasks API that requires downloading separate `.task` model files. The pinned version is
> the standard setup used by most beginner tutorials and works out of the box.

## Usage

### 1. Run on a static image

```bash
python pose_estimation.py --mode image --source images/sample.jpg --output outputs/result.jpg
```

This will:
- Detect the pose in `sample.jpg`
- Print sample landmark coordinates to the terminal
- Save the annotated image to `outputs/result.jpg`

### 2. Run on webcam (live)

```bash
python pose_estimation.py --mode webcam
```

A window will open showing your live camera feed with the pose skeleton overlaid.
Press **`q`** to quit.

If you have multiple cameras, select a different one:
```bash
python pose_estimation.py --mode webcam --camera 1
```

## How It Works

1. **Input** — an image is loaded from disk, or frames are captured from the webcam.
2. **Color Conversion** — OpenCV loads images in BGR; MediaPipe expects RGB, so each frame is converted.
3. **Pose Detection** — the RGB frame is passed to MediaPipe's `Pose` model, which returns 33
   normalized landmarks (`x`, `y`, `z`, `visibility`) per detected person.
4. **Visualization** — landmarks and skeleton connections are drawn on the original frame using
   MediaPipe's drawing utilities.
5. **Output** — the annotated image is saved (image mode) or displayed live (webcam mode).

## Applications

- Fitness and yoga apps (rep counting, form checking)
- Posture correction tools
- Gesture/activity recognition
- Sports performance analysis
- AR filters and motion capture

## Limitations

- Detects a **single person** per frame (multi-person requires a different model)
- Accuracy drops in poor lighting, occlusion, or when the body is partially out of frame

## Future Improvements

- Calculate joint angles for exercise-form feedback
- Export landmark data to CSV for analysis
- Support video file input (not just webcam/images)
- Add multi-person pose estimation

## License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.

## Acknowledgments

- [MediaPipe](https://github.com/google/mediapipe) by Google for the pre-trained pose model
- [OpenCV](https://opencv.org/) for image and video processing
