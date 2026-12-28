"""Streamlit interface for two-video dance / exercise pose comparison."""
from pathlib import Path
import tempfile

import streamlit as st

from pose_compare import compare_videos

st.set_page_config(page_title="Virtual Dance Tutor", layout="wide")
st.title("💃 Virtual Dance Tutor")
st.caption("Compare pose landmarks from a reference video and a practice video. "
           "The reported value is deviation, not an accuracy percentage.")

with st.sidebar:
    st.header("Upload MP4 videos")
    reference = st.file_uploader("Reference video", type=["mp4"], key="reference")
    performance = st.file_uploader("Practice video", type=["mp4"], key="performance")

if reference and performance:
    col1, col2 = st.columns(2)
    with col1:
        st.video(reference)
    with col2:
        st.video(performance)

    if st.button("Compare poses", type="primary"):
        try:
            with st.spinner("Processing both videos…"):
                with tempfile.TemporaryDirectory(prefix="virtual_dance_tutor_") as temp:
                    workdir = Path(temp)
                    ref_path = workdir / "reference.mp4"
                    perf_path = workdir / "performance.mp4"
                    ref_path.write_bytes(reference.getvalue())
                    perf_path.write_bytes(performance.getvalue())
                    report = compare_videos(ref_path, perf_path, workdir / "results")
                    chart_bytes = Path(report["chart"]).read_bytes()
            st.success("Comparison completed")
            a, b = st.columns(2)
            a.metric("Paired frames with detectable poses", report["frames_compared"])
            b.metric("Mean normalized deviation (lower is better)", f'{report["mean_deviation"]:.3f}')
            st.write(
                "**Last valid frame — most different joint:** "
                f'{report["highest_deviation_joint_in_last_valid_frame"]}'
            )
            st.image(chart_bytes, caption="Normalized pose deviation across compared frames")
            st.download_button(
                "Download score trend",
                data=chart_bytes,
                file_name="score_trend.png",
                mime="image/png",
            )
        except Exception as exc:
            st.error(f"Comparison failed: {exc}")
else:
    st.info("Upload both reference and practice MP4 videos to begin.")
