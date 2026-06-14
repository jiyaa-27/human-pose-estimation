"""
Human Pose Estimation System (Beginner Level)
-----------------------------------------------
Uses MediaPipe Pose + OpenCV to detect and visualize 33 body landmarks
on a human body, from either a static image or a live webcam feed.

Usage:
    python pose_estimation.py --mode image --source path/to/photo.jpg --output result.jpg
    python pose_estimation.py --mode webcam
"""

import argparse
import sys

import cv2
import mediapipe as mp

# ----------------------------------------------------------------------
# Initialize MediaPipe Pose
# ----------------------------------------------------------------------
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles


def run_on_image(image_path, output_path="output_image.jpg"):
    """Detect pose landmarks on a single static image and save the result.

    Returns True if a pose was detected, False otherwise (including read errors).
    """
    image = cv2.imread(image_path)
    if image is None:
        print(f"Error: could not read image at '{image_path}'")
        return False

    # MediaPipe expects RGB images; OpenCV loads BGR by default.
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    with mp_pose.Pose(static_image_mode=True, model_complexity=1) as pose:
        results = pose.process(rgb_image)

        if results.pose_landmarks:
            mp_drawing.draw_landmarks(
                image,
                results.pose_landmarks,
                mp_pose.POSE_CONNECTIONS,
                landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style(),
            )
            print("Pose detected! Landmarks drawn on the image.")

            print("\nSample landmark coordinates (x, y, z, visibility):")
            for idx, lm in enumerate(results.pose_landmarks.landmark[:5]):
                name = mp_pose.PoseLandmark(idx).name
                print(f"  {name}: x={lm.x:.3f}, y={lm.y:.3f}, z={lm.z:.3f}, visibility={lm.visibility:.3f}")

            cv2.imwrite(output_path, image)
            print(f"\nOutput saved to: {output_path}")
            return True
        else:
            print("No pose detected in the image.")
            cv2.imwrite(output_path, image)
            return False


def run_on_webcam(camera_index=0):
    """Run real-time pose detection using the webcam.

    Press 'q' to quit the window.
    """
    cap = cv2.VideoCapture(camera_index)

    if not cap.isOpened():
        print("Error: could not access the webcam.")
        return

    with mp_pose.Pose(
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
        model_complexity=1,
    ) as pose:

        print("Starting webcam feed. Press 'q' to quit.")

        while cap.isOpened():
            success, frame = cap.read()
            if not success:
                print("Failed to read frame from webcam.")
                break

            # Convert BGR -> RGB for MediaPipe processing.
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb_frame)

            if results.pose_landmarks:
                mp_drawing.draw_landmarks(
                    frame,
                    results.pose_landmarks,
                    mp_pose.POSE_CONNECTIONS,
                    landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style(),
                )

            cv2.imshow("Human Pose Estimation", frame)

            if cv2.waitKey(5) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()


def main():
    parser = argparse.ArgumentParser(description="Human Pose Estimation System")
    parser.add_argument(
        "--mode", choices=["image", "webcam"], required=True,
        help="Choose 'image' for a static image or 'webcam' for live video.",
    )
    parser.add_argument(
        "--source", type=str, default=None,
        help="Path to the input image (required if mode='image').",
    )
    parser.add_argument(
        "--output", type=str, default="output_image.jpg",
        help="Path to save the output image (only used in image mode).",
    )
    parser.add_argument(
        "--camera", type=int, default=0,
        help="Camera device index for webcam mode (default: 0).",
    )

    args = parser.parse_args()

    if args.mode == "image":
        if not args.source:
            print("Error: please provide --source path/to/image.jpg for image mode.")
            sys.exit(1)
        run_on_image(args.source, args.output)
    elif args.mode == "webcam":
        run_on_webcam(args.camera)


if __name__ == "__main__":
    main()
