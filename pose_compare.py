"""Compare two videos with MediaPipe pose landmarks.

Usage:
    python pose_compare.py reference.mp4 performance.mp4 --output-dir results
The deviation is a normalized distance, NOT an accuracy percentage.
"""
import argparse
from pathlib import Path

import cv2
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mediapipe as mp
import numpy as np


def landmarks_from_frame(frame, detector):
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = detector.process(image)
    if not result.pose_landmarks:
        return None
    return np.asarray(
        [[point.x, point.y] for point in result.pose_landmarks.landmark],
        dtype=float,
    )


def normalized_pose(points):
    """Center around hips and scale by shoulder/hip geometry."""
    hips = (points[23] + points[24]) / 2
    shoulders = (points[11] + points[12]) / 2
    torso = np.linalg.norm(shoulders - hips)
    scale = max(float(torso), 1e-6)
    return (points - hips) / scale


def compare_poses(reference, performance):
    if reference is None or performance is None:
        return None, None
    distances = np.linalg.norm(
        normalized_pose(reference) - normalized_pose(performance), axis=1
    )
    return float(distances.mean()), int(np.argmax(distances))


def compare_videos(reference_path, performance_path, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    reference = cv2.VideoCapture(str(reference_path))
    performance = cv2.VideoCapture(str(performance_path))
    if not reference.isOpened() or not performance.isOpened():
        reference.release()
        performance.release()
        raise ValueError("Could not open one or both videos. Check MP4 encoding and paths.")

    scores = []
    frame_numbers = []
    worst_joint = None
    mp_pose = mp.solutions.pose
    frame_index = 0
    try:
        with mp_pose.Pose(static_image_mode=False, min_detection_confidence=0.5,
                          min_tracking_confidence=0.5) as ref_pose, \
             mp_pose.Pose(static_image_mode=False, min_detection_confidence=0.5,
                          min_tracking_confidence=0.5) as perf_pose:
            while True:
                ok_ref, ref_frame = reference.read()
                ok_perf, perf_frame = performance.read()
                if not (ok_ref and ok_perf):
                    break
                frame_index += 1
                ref_points = landmarks_from_frame(ref_frame, ref_pose)
                perf_points = landmarks_from_frame(perf_frame, perf_pose)
                score, joint = compare_poses(ref_points, perf_points)
                if score is not None:
                    frame_numbers.append(frame_index)
                    scores.append(score)
                    worst_joint = mp_pose.PoseLandmark(joint).name.replace("_", " ").lower()
    finally:
        reference.release()
        performance.release()

    if not scores:
        raise ValueError("No matching frames with detectable poses in both videos.")

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(frame_numbers, scores)
    ax.set(xlabel="Paired frame", ylabel="Normalized mean joint deviation",
           title="Pose difference over time")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    chart = output_dir / "score_trend.png"
    fig.savefig(chart, dpi=140)
    plt.close(fig)
    return {
        "frames_compared": len(scores),
        "mean_deviation": float(np.mean(scores)),
        "highest_deviation_joint_in_last_valid_frame": worst_joint,
        "chart": str(chart),
    }


def main():
    parser = argparse.ArgumentParser(description="Compare reference and performance videos.")
    parser.add_argument("reference", type=Path)
    parser.add_argument("performance", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    report = compare_videos(args.reference, args.performance, args.output_dir)
    for key, value in report.items():
        print(f"{key}: {value}")


if __name__ == "__main__":
    main()
