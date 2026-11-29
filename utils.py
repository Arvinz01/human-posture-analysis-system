import math
import csv
from pathlib import Path
from datetime import datetime

def calculate_angle(a, b, c):
    """
    Calculate angle ABC where b is the middle point.
    Points must be in (x, y) format.
    """
    ax, ay = a
    bx, by = b
    cx, cy = c

    radians = math.atan2(cy - by, cx - bx) - math.atan2(ay - by, ax - bx)
    angle = abs(radians * 180.0 / math.pi)

    if angle > 180:
        angle = 360 - angle

    return angle


def landmark_xy(landmarks, index):
    """
    Return normalized x,y coordinates from MediaPipe landmark list.
    """
    landmark = landmarks[index]
    return (landmark.x, landmark.y)


def save_log(exercise, status, feedback, angles):
    """
    Save posture result into CSV file.
    """
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)
    file_path = output_dir / "posture_log.csv"

    file_exists = file_path.exists()

    with open(file_path, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "timestamp",
                "exercise",
                "status",
                "feedback",
                "left_knee_angle",
                "right_knee_angle",
                "left_elbow_angle",
                "right_elbow_angle",
                "back_angle"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            exercise,
            status,
            feedback,
            round(angles.get("left_knee", 0), 2),
            round(angles.get("right_knee", 0), 2),
            round(angles.get("left_elbow", 0), 2),
            round(angles.get("right_elbow", 0), 2),
            round(angles.get("back", 0), 2)
        ])
