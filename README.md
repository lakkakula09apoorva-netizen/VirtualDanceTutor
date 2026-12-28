# Virtual Dance Tutor — AI Pose Comparison & Performance Analysis

Virtual Dance Tutor (Seekh) is a computer vision project built with Python and Streamlit to help users compare their dance or exercise movements with a reference video. It uses MediaPipe pose estimation to extract body landmarks and visualize differences in movement.

## 🎥 Project Demo

[Watch the complete project demonstration on Google Drive](https://drive.google.com/file/d/1uSBsB0418iUJ-7luUDRPxxND2CKzuM-Y/view?usp=drivesdk)

## Key Features

- AI-based body pose estimation using MediaPipe
- Dance and exercise video comparison
- Custom reference and practice video uploads
- Frame-by-frame landmark comparison
- Performance deviation trend visualization
- Interactive Streamlit dashboard
- Downloadable comparison graph

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | Python |
| Pose estimation | MediaPipe |
| Video processing | OpenCV |
| Numerical analysis | NumPy |
| Visualization | Matplotlib |

## System Workflow

```mermaid
flowchart TD
    A[Reference video] --> C[Pose landmark extraction]
    B[Practice video] --> C
    C --> D[Landmark normalization]
    D --> E[Frame-by-frame comparison]
    E --> F[Movement deviation analysis]
    F --> G[Results and trend visualization]
```

## Applications

- **Dance learning:** Compare practice movements with a reference performance.
- **Exercise training:** Identify differences between practice and reference poses.
- **Skill improvement:** Compare results across repeated practice sessions.

## Project Structure

```text
VirtualDanceTutor/
├── app.py
├── pose_compare.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Usage

Python 3.11 is recommended.

```bash
git clone https://github.com/lakkakula09apoorva-netizen/VirtualDanceTutor.git
cd VirtualDanceTutor
python -m pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501, upload a reference and a practice MP4, and click **Compare poses**.

## Output

The application displays the number of valid compared frames, mean normalized pose deviation, the most different joint in the last valid frame, and a downloadable trend graph. Lower deviation indicates closer poses under the implemented calculation; it is not a validated accuracy percentage. The linked demonstration shows the original project; the current repository uses an updated comparison implementation.

## Future Enhancements

- Real-time webcam analysis
- AI-based improvement suggestions
- Personalized training recommendations
- Video synchronization and improved movement comparison
- Multi-user dashboard
- Cloud deployment
- Mobile integration

## License

This project is intended for educational, research, and demonstration purposes.
