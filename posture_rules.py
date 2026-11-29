import mediapipe as mp
from utils import calculate_angle, landmark_xy

mp_pose = mp.solutions.pose


def get_body_angles(landmarks):
    """
    Extract important body angles for exercise posture analysis.
    """
    left_shoulder = landmark_xy(landmarks, mp_pose.PoseLandmark.LEFT_SHOULDER.value)
    right_shoulder = landmark_xy(landmarks, mp_pose.PoseLandmark.RIGHT_SHOULDER.value)

    left_elbow = landmark_xy(landmarks, mp_pose.PoseLandmark.LEFT_ELBOW.value)
    right_elbow = landmark_xy(landmarks, mp_pose.PoseLandmark.RIGHT_ELBOW.value)

    left_wrist = landmark_xy(landmarks, mp_pose.PoseLandmark.LEFT_WRIST.value)
    right_wrist = landmark_xy(landmarks, mp_pose.PoseLandmark.RIGHT_WRIST.value)

    left_hip = landmark_xy(landmarks, mp_pose.PoseLandmark.LEFT_HIP.value)
    right_hip = landmark_xy(landmarks, mp_pose.PoseLandmark.RIGHT_HIP.value)

    left_knee = landmark_xy(landmarks, mp_pose.PoseLandmark.LEFT_KNEE.value)
    right_knee = landmark_xy(landmarks, mp_pose.PoseLandmark.RIGHT_KNEE.value)

    left_ankle = landmark_xy(landmarks, mp_pose.PoseLandmark.LEFT_ANKLE.value)
    right_ankle = landmark_xy(landmarks, mp_pose.PoseLandmark.RIGHT_ANKLE.value)

    left_knee_angle = calculate_angle(left_hip, left_knee, left_ankle)
    right_knee_angle = calculate_angle(right_hip, right_knee, right_ankle)

    left_elbow_angle = calculate_angle(left_shoulder, left_elbow, left_wrist)
    right_elbow_angle = calculate_angle(right_shoulder, right_elbow, right_wrist)

    # Back angle using shoulder, hip, ankle.
    # This is mainly useful for plank/push-up body alignment.
    left_back_angle = calculate_angle(left_shoulder, left_hip, left_ankle)
    right_back_angle = calculate_angle(right_shoulder, right_hip, right_ankle)
    back_angle = (left_back_angle + right_back_angle) / 2

    return {
        "left_knee": left_knee_angle,
        "right_knee": right_knee_angle,
        "left_elbow": left_elbow_angle,
        "right_elbow": right_elbow_angle,
        "back": back_angle
    }


def analyze_squat(angles):
    """
    Squat posture rule:
    Correct squat is detected when knee angle is roughly between 70 and 120 degrees.
    Too high means the user has not bent low enough.
    Too low means the knee bend may be excessive.
    """
    knee_angle = (angles["left_knee"] + angles["right_knee"]) / 2

    if 70 <= knee_angle <= 120:
        return "Correct Posture", "Good squat depth"
    elif knee_angle > 120:
        return "Incorrect Posture", "Bend lower"
    else:
        return "Incorrect Posture", "Do not bend too low"


def analyze_pushup(angles):
    """
    Push-up posture rule:
    Elbow angle should bend enough during push-up movement.
    Back angle should stay almost straight.
    """
    elbow_angle = (angles["left_elbow"] + angles["right_elbow"]) / 2
    back_angle = angles["back"]

    if back_angle < 150:
        return "Incorrect Posture", "Straighten back"
    elif 70 <= elbow_angle <= 120:
        return "Correct Posture", "Good push-up position"
    elif elbow_angle > 120:
        return "Incorrect Posture", "Bend elbows more"
    else:
        return "Incorrect Posture", "Do not bend elbows too much"


def analyze_plank(angles):
    """
    Plank posture rule:
    Shoulder-hip-ankle alignment should be close to straight.
    """
    back_angle = angles["back"]

    if 160 <= back_angle <= 180:
        return "Correct Posture", "Good plank alignment"
    elif back_angle < 160:
        return "Incorrect Posture", "Keep body straight"
    else:
        return "Incorrect Posture", "Adjust body position"


def analyze_posture(exercise, angles):
    if exercise == "squat":
        return analyze_squat(angles)
    if exercise == "pushup":
        return analyze_pushup(angles)
    if exercise == "plank":
        return analyze_plank(angles)

    return "Unknown", "Select exercise mode"
