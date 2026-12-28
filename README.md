# Virtual Dance Tutor

A Python and Streamlit prototype for comparing **reference** and **practice** dance or exercise videos using MediaPipe body-pose landmarks.

## What it does

- Accepts two MP4 files through a Streamlit interface.
- Extracts 2D body landmarks frame by frame using MediaPipe Pose.
- Centers and scales landmarks by torso length, then calculates mean joint-distance deviation.
- Displays the number of valid paired frames, average deviation, the highest-deviation joint in the last valid frame, and a downloadable deviation-trend chart.
- Processes uploaded videos in a temporary directory; the repository does not contain personal video samples.

**Important:** The deviation is **not** a percentage, medical assessment, objective movement-quality rating, or validated coaching score. A **lower** deviation means the compared 2D poses are closer under this calculation. Results are sensitive to camera viewpoint, framing, lighting, tracking failures, video synchronization and different frame rates. Videos are compared by frame order, not by dance-beat or time alignment.

## Stack

Python · Streamlit · MediaPipe Pose · OpenCV · NumPy · Matplotlib

## Project structure

```text
VirtualDanceTutor/
├── app.py             # Upload UI, charts and report
├── pose_compare.py    # Pose extraction and comparison logic
├── requirements.txt   # Python dependencies
├── .gitignore         # Prevents accidental upload of local videos and outputs
└── README.md
```

## Run locally

Use **Python 3.11** for the dependency versions listed here.

```bash
git clone https://github.com/lakkakula09apoorva-netizen/VirtualDanceTutor.git
cd VirtualDanceTutor
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `\.venv\Scripts\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install and start:

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit (typically `http://localhost:8501`). Upload a reference MP4 and a practice MP4, then choose **Compare poses**.

### Command-line comparison

```bash
python pose_compare.py path/to/reference.mp4 path/to/practice.mp4 --output-dir results
```

The script prints a summary and writes `results/score_trend.png`. Both input videos must decode in OpenCV and contain detectable poses in at least one pair of frames.

## How comparison works

```text
Reference MP4 ──> Decode frames ──> MediaPipe Pose ──┐
                                                     ├──> Center/scale landmarks
Practice MP4  ──> Decode frames ──> MediaPipe Pose ──┘            │
                                                                  ▼
                                                     Mean 2D joint deviation
                                                                  │
                                                                  ▼
                                                      Summary + trend chart
```

The original ZIP contained absolute paths tied to another Windows computer, and its comparison script ignored the uploaded file paths. This version accepts the supplied paths and runs without opening a desktop OpenCV window.

## Limitations and future work

This is a **prototype**, not a deployed or benchmarked coaching system. It does not currently handle temporal alignment, occlusion correction, per-user history, live webcam feedback, or real-time motion guidance. Future improvements could include timestamp synchronization, per-joint trend reports, video overlays, and testing on diverse camera setups.

## Data and privacy

Uploaded videos are processed locally in a temporary directory. Do not upload videos containing people without their permission. Example videos, personal uploads, generated charts, credentials, and local virtual environments are excluded from Git.

## License

No open-source license has been selected. Contact the repository owner regarding reuse permissions.
