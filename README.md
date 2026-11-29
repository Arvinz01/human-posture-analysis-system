# Human Posture Analysis System

This project is based on the proposal: **Human Posture Analysis System for Exercise Posture Monitoring Using Computer Vision**.

## Features
- Real-time webcam posture monitoring
- MediaPipe Pose landmark detection
- Joint-angle analysis
- Supports:
  - Squat
  - Push-up
  - Plank
- Gives posture feedback such as:
  - Correct Posture
  - Bend Lower
  - Straighten Back
  - Raise Hips
  - Lower Hips
- Saves prediction logs into `outputs/posture_log.csv`

## Installation

```bash
pip install -r requirements.txt
```

## Run the project

```bash
python app.py
```

## Controls

Press:
- `1` for Squat
- `2` for Push-up
- `3` for Plank
- `q` to quit

## Notes
Use good lighting and place your full body inside the camera frame.
For best results, keep the camera at side view for squat/push-up/plank.
