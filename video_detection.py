import streamlit as st
import cv2
import tempfile
import os
import pandas as pd
import plotly.express as px
from collections import Counter
from pathlib import Path
from ultralytics import YOLO


@st.cache_resource
def load_video_model():
    return YOLO(str(Path(__file__).parent / "yolov8n.pt"))


def show_video_detection():

    st.subheader("AI Video Traffic Analytics")
    st.caption("YOLOv8 • Vehicle Tracking • Traffic Intelligence")

    video = st.file_uploader(
        "Upload Traffic Video",
        type=["mp4", "avi", "mov"]
    )

    confidence = st.slider(
        "Detection Confidence",
        0.10, 0.90, 0.35
    )

    road = st.selectbox(
        "Traffic Camera Direction",
        ["North", "South", "East", "West"]
    )

    if video is not None:

        if st.button("Start AI Video Analysis", type="primary"):

            model = load_video_model()

            temp = tempfile.NamedTemporaryFile(
                delete=False,
                suffix=Path(video.name).suffix
            )

            temp.write(video.getvalue())
            temp.close()

            cap = cv2.VideoCapture(temp.name)

            screen = st.empty()
            stats = st.empty()
            progress = st.progress(0)

            total_frames = int(
                cap.get(cv2.CAP_PROP_FRAME_COUNT)
            )

            frame_number = 0
            peak = 0
            unique = {}
            history = []
            counts = Counter()

            try:

                while cap.isOpened():

                    success, frame = cap.read()

                    if not success:
                        break

                    frame_number += 1

                    results = model.track(
                        frame,
                        persist=frame_number > 1,
                        conf=confidence,
                        classes=[1, 2, 3, 5, 7],
                        tracker="bytetrack.yaml",
                        device="cpu",
                        imgsz=480,
                        verbose=False
                    )

                    result = results[0]
                    counts = Counter()

                    for box in result.boxes:

                        name = model.names[int(box.cls.item())]
                        counts[name] += 1

                        if box.id is not None:
                            unique[int(box.id.item())] = name

                    current = sum(counts.values())
                    peak = max(peak, current)

                    history.append({
                        "Frame": frame_number,
                        "Vehicles": current
                    })

                    screen.image(
                        result.plot(),
                        channels="BGR",
                        width="stretch"
                    )

                    with stats.container():

                        a, b, c = st.columns(3)

                        a.metric("Current Vehicles", current)
                        b.metric("Peak Vehicles", peak)
                        c.metric("Tracked IDs", len(unique))

                        if current >= 15:
                            st.error("HEAVY TRAFFIC")
                        elif current >= 8:
                            st.warning("MODERATE TRAFFIC")
                        else:
                            st.success("LIGHT TRAFFIC")

                    if total_frames > 0:
                        progress.progress(
                            min(frame_number / total_frames, 1.0)
                        )

            finally:
                cap.release()
                os.unlink(temp.name)

            if not history:
                st.error("Video could not be processed.")
                return

            progress.progress(1.0)

            st.session_state["video_report"] = {
                "history": history,
                "counts": dict(Counter(unique.values())),
                "peak": peak,
                "road": road,
                "tracked": len(unique)
            }

    report = st.session_state.get("video_report")

    if report:

        st.success("Video Analysis Completed!")

        st.subheader("Vehicle Classification")

        df = pd.DataFrame(
            list(report["counts"].items()),
            columns=["Vehicle", "Count"]
        )

        if not df.empty:

            fig = px.bar(
                df,
                x="Vehicle",
                y="Count",
                color="Vehicle",
                template="plotly_dark"
            )

            st.plotly_chart(fig, width="stretch")

        history_df = pd.DataFrame(report["history"])

        fig = px.line(
            history_df,
            x="Frame",
            y="Vehicles",
            template="plotly_dark"
        )

        st.plotly_chart(fig, width="stretch")

        st.subheader("AI Signal Recommendation")

        peak = report["peak"]

        duration = min(60, max(15, peak * 3))

        a, b = st.columns(2)

        a.metric("Priority Road", report["road"])
        b.metric("Suggested Green Time", f"{duration} sec")

        st.caption(
            "Simulated recommendation, not real signal control."
        )

        st.download_button(
            "Download Traffic Report",
            history_df.to_csv(index=False),
            file_name="traffic_report.csv",
            mime="text/csv"
        )