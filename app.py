import cv2
import mediapipe as mp
from posture_rules import get_body_angles, analyze_posture
from utils import save_log

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

EXERCISE_MODES = {
    "1": "squat",
    "2": "pushup",
    "3": "plank"
}


def draw_text(frame, text, position, scale=0.8, thickness=2):
    cv2.putText(
        frame,
        text,
        position,
        cv2.FONT_HERSHEY_SIMPLEX,
        scale,
        (255, 255, 255),
        thickness,
        cv2.LINE_AA
    )


def main():
    current_exercise = "squat"
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Error: Webcam could not be opened.")
        return

    with mp_pose.Pose(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5
    ) as pose:

        while cap.isOpened():
            success, frame = cap.read()

            if not success:
                print("Error: Could not read webcam frame.")
                break

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb_frame)

            status = "No Person Detected"
            feedback = "Show full body in camera"
            angles = {}

            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                angles = get_body_angles(landmarks)
                status, feedback = analyze_posture(current_exercise, angles)

                mp_drawing.draw_landmarks(
                    frame,
                    results.pose_landmarks,
                    mp_pose.POSE_CONNECTIONS
                )

                save_log(current_exercise, status, feedback, angles)

            # Header panel
            cv2.rectangle(frame, (0, 0), (frame.shape[1], 130), (0, 0, 0), -1)

            draw_text(frame, "Human Posture Analysis System", (20, 30), 0.8)
            draw_text(frame, "Press 1=Squat | 2=Push-up | 3=Plank | q=Quit", (20, 65), 0.6)
            draw_text(frame, f"Mode: {current_exercise.upper()}", (20, 100), 0.7)
            draw_text(frame, f"Result: {status}", (330, 100), 0.7)
            draw_text(frame, f"Feedback: {feedback}", (20, 155), 0.7)

            if angles:
                draw_text(frame, f"Knee L/R: {angles['left_knee']:.1f}/{angles['right_knee']:.1f}", (20, 195), 0.6)
                draw_text(frame, f"Elbow L/R: {angles['left_elbow']:.1f}/{angles['right_elbow']:.1f}", (20, 225), 0.6)
                draw_text(frame, f"Back Angle: {angles['back']:.1f}", (20, 255), 0.6)

            cv2.imshow("Human Posture Analysis System", frame)

            key = cv2.waitKey(10) & 0xFF

            if chr(key) in EXERCISE_MODES:
                current_exercise = EXERCISE_MODES[chr(key)]

            if key == ord("q"):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
