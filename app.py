import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
from pathlib import Path
from datetime import date
from PIL import Image

from traffic_prediction import predict_traffic
from signal_control import smart_signal
from traffic_simulation import show_simulation
from route_planning import (
    graph, positions, bfs_route,
    dfs_route, astar_route, route_distance
)

st.set_page_config(
    page_title="TrafficVision AI",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE = Path(__file__).resolve().parent

# =========================
# PROFESSIONAL THEME
# =========================

st.markdown("""
<style>
.stApp {
    background: #F1F5F9;
    color: #0F172A;
}
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,#071426,#142B50
    );
}
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #FFFFFF !important;
}
[data-testid="stHeader"] {
    background: transparent;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}
.hero {
    background: linear-gradient(
        120deg,#071426,#123D80
    );
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    color: white !important;
    font-size: 32px;
    margin: 0;
}
.hero p {
    color: #CBD5E1 !important;
    margin-top: 8px;
}
[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #DCE5F0;
    box-shadow: 0 4px 15px #00000008;
}
[data-testid="stMetricValue"] {
    color: #123D80;
}
.stButton > button {
    background: #2563EB;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: bold;
    min-height: 45px;
    width: 100%;
}
.stButton > button:hover {
    background: #1D4ED8;
    color: white;
}
.signal {
    background: linear-gradient(
        145deg,#0F172A,#1E3A5F
    );
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    color: white;
}
.signal h3 {
    color: white !important;
}
.signal p {
    color: #CBD5E1 !important;
}
.info-card {
    background: white;
    border: 1px solid #DCE5F0;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 15px;
    color: #0F172A;
}
</style>
""", unsafe_allow_html=True)


# =========================
# HELPER FUNCTIONS
# =========================

def hero(title, subtitle):
    st.markdown(f"""
    <div class="hero">
        <h1>{title}</h1>
        <p>{subtitle}</p>
    </div>
    """, unsafe_allow_html=True)


def chart(fig):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(color="#0F172A"),
        margin=dict(l=30, r=30, t=45, b=30)
    )
    st.plotly_chart(fig, use_container_width=True)


@st.cache_resource
def load_metrics():
    return joblib.load(
        BASE / "models" / "metrics.pkl"
    )


metrics = load_metrics()


# =========================
# SIDEBAR
# =========================

st.sidebar.title("🚦 TrafficVision AI")
st.sidebar.caption("SMART CITY INTELLIGENCE")
st.sidebar.divider()

page = st.sidebar.radio(
    "MAIN MENU",
    [
        "🏠 Dashboard",
        "📈 Traffic Prediction",
        "🚦 Smart Signals",
        "🚑 Emergency Routing",
        "📷 Vehicle Detection",
        "🎥 Video Detection",
        "📊 Model Performance",
        "ℹ️ About Project"
    ]
)

st.sidebar.divider()
st.sidebar.success("ML Metrics Loaded")
st.sidebar.caption("Artificial Intelligence Lab")
st.sidebar.caption("TrafficVision AI | Version 3.0")


# =========================
# DASHBOARD
# =========================

if page == "🏠 Dashboard":

    hero(
        "TrafficVision AI",
        "Intelligent Traffic Management and Smart City Analytics"
    )

    st.caption(
        "AI POWERED • MACHINE LEARNING • COMPUTER VISION"
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Model R² Score",
        f"{metrics['r2'] * 100:.2f}%"
    )

    c2.metric(
        "Dataset Records",
        "48,204"
    )

    c3.metric(
        "Mean Absolute Error",
        f"{metrics['mae']:.1f}"
    )

    c4.metric(
        "Routing Algorithms",
        "3"
    )

    st.subheader("24-Hour Traffic Forecast")

    hours = list(range(24))

    volumes = [
        predict_traffic(
            h, 0, 11, 25, 0, 0, 30
        )[0]
        for h in hours
    ]

    df = pd.DataFrame({
        "Hour": hours,
        "Vehicles": volumes
    })

    left, right = st.columns([2, 1])

    with left:

        fig = px.area(
            df,
            x="Hour",
            y="Vehicles",
            title="Predicted Traffic Volume",
            color_discrete_sequence=["#2563EB"]
        )

        chart(fig)

    with right:

        peak_hour = int(
            df.loc[df["Vehicles"].idxmax(), "Hour"]
        )

        st.markdown("### Traffic Insights")

        st.metric(
            "Peak Traffic",
            f"{max(volumes):,.0f}"
        )

        st.metric(
            "Peak Hour",
            f"{peak_hour:02d}:00"
        )

        st.metric(
            "Average Volume",
            f"{sum(volumes)/24:,.0f}"
        )

    st.subheader("Intelligent System Modules")

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="info-card">
        <h3>📈 Traffic Forecasting</h3>
        Predict traffic volume using machine learning.
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
        <h3>🚦 Adaptive Signals</h3>
        Simulate intelligent traffic signal decisions.
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="info-card">
        <h3>🚑 Emergency Routing</h3>
        Compare routes using AI search algorithms.
        </div>
        """, unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="info-card">
        <h3>📷 Vehicle Detection</h3>
        Detect vehicles using YOLO computer vision.
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="info-card">
        <h3>🎥 Video Analytics</h3>
        Analyze vehicles in uploaded traffic videos.
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="info-card">
        <h3>📊 Model Evaluation</h3>
        Review machine learning performance.
        </div>
        """, unsafe_allow_html=True)

    st.caption(
        "Forecast based on historical US highway data "
        "and example weather conditions."
    )


# =========================
# TRAFFIC PREDICTION
# =========================

elif page == "📈 Traffic Prediction":

    hero(
        "AI Traffic Prediction",
        "Machine learning based traffic volume forecasting"
    )

    with st.form("prediction_form"):

        c1, c2, c3 = st.columns(3)

        with c1:

            selected_date = st.date_input(
                "Select Date",
                date.today()
            )

            hour = st.slider(
                "Hour of Day",
                0, 23, 12
            )

        with c2:

            temp = st.slider(
                "Temperature °C",
                -20, 50, 25
            )

            rain = st.number_input(
                "Rainfall (mm)",
                min_value=0.0,
                value=0.0
            )

        with c3:

            snow = st.number_input(
                "Snowfall (mm)",
                min_value=0.0,
                value=0.0
            )

            clouds = st.slider(
                "Cloud Coverage %",
                0, 100, 30
            )

        submitted = st.form_submit_button(
            "Predict Traffic"
        )

    if submitted:

        volume, status = predict_traffic(
            hour,
            selected_date.weekday(),
            selected_date.month,
            temp,
            rain,
            snow,
            clouds
        )

        a, b = st.columns(2)

        a.metric(
            "Predicted Vehicles / Hour",
            f"{volume:,.0f}"
        )

        b.metric(
            "Traffic Condition",
            status
        )

        if "heavy" in status.lower():
            st.error("Heavy traffic predicted.")

        elif "moderate" in status.lower():
            st.warning("Moderate traffic predicted.")

        else:
            st.success("Traffic condition: " + status)

        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=volume,
            title={"text": "Traffic Volume"},
            gauge={
                "axis": {
                    "range": [0, max(8000, volume)]
                },
                "bar": {"color": "#2563EB"},
                "steps": [
                    {
                        "range": [0, 2500],
                        "color": "#BBF7D0"
                    },
                    {
                        "range": [2500, 5000],
                        "color": "#FDE68A"
                    },
                    {
                        "range": [5000, max(8000, volume)],
                        "color": "#FECACA"
                    }
                ]
            }
        ))

        chart(fig)

    st.caption(
        "Historical-data prediction, not live traffic data."
    )


# =========================
# SMART SIGNALS
# =========================

elif page == "🚦 Smart Signals":

    hero(
        "Intelligent Traffic Signals",
        "Adaptive signal control and emergency priority"
    )

    roads = [
        "North", "South",
        "East", "West"
    ]

    traffic = {}

    cols = st.columns(4)

    for col, road in zip(cols, roads):

        with col:

            traffic[road] = st.slider(
                road,
                0, 8000, 1500,
                key="traffic_" + road
            )

    emergency = st.selectbox(
        "Emergency Vehicle Direction",
        ["None"] + roads
    )

    signals = smart_signal(
        traffic,
        None if emergency == "None" else emergency
    )

    show_simulation(signals)

    cols = st.columns(4)

    for col, (road, info) in zip(
        cols, signals.items()
    ):

        green = info["signal"] == "GREEN"

        red = "#334155" if green else "#EF4444"

        light = "#22C55E" if green else "#334155"

        with col:

            st.markdown(f"""
            <div class="signal">
                <h3>{road}</h3>

                <div style="
                background:{red};
                width:45px;
                height:45px;
                border-radius:50%;
                margin:10px auto;">
                </div>

                <div style="
                background:#334155;
                width:45px;
                height:45px;
                border-radius:50%;
                margin:10px auto;">
                </div>

                <div style="
                background:{light};
                width:45px;
                height:45px;
                border-radius:50%;
                margin:10px auto;">
                </div>

                <h3>{info['signal']}</h3>
                <p>{info['duration']} Seconds</p>
            </div>
            """, unsafe_allow_html=True)

    if emergency != "None":

        st.warning(
            "🚑 Emergency Priority: " + emergency
        )

    st.subheader("Traffic Density Analysis")

    df = pd.DataFrame({
        "Road": list(traffic.keys()),
        "Vehicles": list(traffic.values())
    })

    fig = px.bar(
        df,
        x="Road",
        y="Vehicles",
        color="Road",
        title="Traffic by Direction"
    )

    chart(fig)

    st.caption(
        "Educational simulation, not a real signal controller."
    )


# =========================
# EMERGENCY ROUTING
# =========================

elif page == "🚑 Emergency Routing":

    hero(
        "Emergency Route Optimization",
        "Compare BFS, DFS and A* search algorithms"
    )

    nodes = list(graph.nodes())

    c1, c2 = st.columns(2)

    with c1:

        start = st.selectbox(
            "Starting Location",
            nodes
        )

    with c2:

        destination = st.selectbox(
            "Destination",
            nodes,
            index=(
                nodes.index("Hospital")
                if "Hospital" in nodes
                else len(nodes) - 1
            )
        )

    if st.button("Find Optimal Route"):

        routes = {
            "BFS": bfs_route(start, destination),
            "DFS": dfs_route(start, destination),
            "A*": astar_route(start, destination)
        }

        valid_routes = {
            name: path
            for name, path in routes.items()
            if path
        }

        if not valid_routes:

            st.error("No available route found.")

        else:

            cols = st.columns(3)

            comparison = []

            for col, (name, path) in zip(
                cols, routes.items()
            ):

                with col:

                    if path:

                        distance = route_distance(path)

                        st.metric(
                            name + " Distance",
                            f"{distance} km"
                        )

                        st.write(" → ".join(map(str, path)))

                        comparison.append({
                            "Algorithm": name,
                            "Distance": distance
                        })

                    else:

                        st.warning(name + ": No route")

            best_name = min(
                valid_routes,
                key=lambda name: route_distance(
                    valid_routes[name]
                )
            )

            best_path = valid_routes[best_name]

            st.success(
                "Shortest returned route: "
                + best_name
                + " | "
                + " → ".join(map(str, best_path))
            )

            fig = go.Figure()

            for u, v in graph.edges():

                x0, y0 = positions[u]
                x1, y1 = positions[v]

                fig.add_trace(go.Scatter(
                    x=[x0, x1],
                    y=[y0, y1],
                    mode="lines",
                    line=dict(
                        color="#94A3B8",
                        width=3
                    ),
                    hoverinfo="skip",
                    showlegend=False
                ))

            for u, v in zip(
                best_path[:-1],
                best_path[1:]
            ):

                x0, y0 = positions[u]
                x1, y1 = positions[v]

                fig.add_trace(go.Scatter(
                    x=[x0, x1],
                    y=[y0, y1],
                    mode="lines",
                    line=dict(
                        color="#22C55E",
                        width=7
                    ),
                    showlegend=False
                ))

            fig.add_trace(go.Scatter(
                x=[positions[n][0] for n in nodes],
                y=[positions[n][1] for n in nodes],
                text=[str(n) for n in nodes],
                mode="markers+text",
                textposition="top center",
                marker=dict(
                    size=25,
                    color="#2563EB"
                ),
                showlegend=False
            ))

            fig.update_layout(
                title="Emergency Road Network",
                height=450,
                xaxis=dict(visible=False),
                yaxis=dict(visible=False)
            )

            chart(fig)

            chart(px.bar(
                pd.DataFrame(comparison),
                x="Algorithm",
                y="Distance",
                color="Algorithm",
                title="Algorithm Comparison"
            ))

    st.caption(
        "Simulated road network, not real navigation."
    )


# =========================
# VEHICLE DETECTION
# =========================

elif page == "📷 Vehicle Detection":

    hero(
        "AI Vehicle Detection",
        "YOLO-powered computer vision and vehicle counting"
    )

    uploaded = st.file_uploader(
        "Upload Traffic Image",
        type=["jpg", "jpeg", "png"]
    )

    confidence = st.slider(
        "Detection Confidence",
        0.10, 0.90, 0.35
    )

    if uploaded is not None:

        image = Image.open(uploaded).convert("RGB")

        st.image(
            image,
            caption="Original Traffic Image",
            width="stretch"
        )

        if st.button("Detect Vehicles"):

            try:

                from vehicle_detection import detect_vehicles

                with st.spinner("Analyzing vehicles..."):

                    result, counts = detect_vehicles(
                        image,
                        confidence
                    )

                st.image(
                    result,
                    caption="AI Detection Result",
                    width="stretch"
                )

                st.metric(
                    "Total Vehicles Detected",
                    sum(counts.values())
                )

                if counts:

                    cols = st.columns(len(counts))

                    for col, (name, count) in zip(
                        cols, counts.items()
                    ):

                        col.metric(
                            name.title(),
                            count
                        )

                    df = pd.DataFrame({
                        "Vehicle": list(counts.keys()),
                        "Count": list(counts.values())
                    })

                    chart(px.bar(
                        df,
                        x="Vehicle",
                        y="Count",
                        color="Vehicle",
                        title="Vehicle Classification"
                    ))

                else:

                    st.warning("No vehicles detected.")

            except Exception as e:

                st.error(str(e))


# =========================
# VIDEO DETECTION
# =========================

elif page == "🎥 Video Detection":

    hero(
        "AI Traffic Video Analytics",
        "YOLO-based vehicle detection in traffic videos"
    )

    try:

        from video_detection import show_video_detection

        show_video_detection()

    except ImportError:

        st.error(
            "Check video_detection.py and make sure "
            "show_video_detection() is defined."
        )

    except Exception as e:

        st.error(str(e))


# =========================
# MODEL PERFORMANCE
# =========================

elif page == "📊 Model Performance":

    hero(
        "Machine Learning Performance",
        "Model evaluation and training dataset overview"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "R² Score",
        f"{metrics['r2']:.4f}"
    )

    c2.metric(
        "Mean Absolute Error",
        f"{metrics['mae']:.2f}"
    )

    c3.metric(
        "Dataset Records",
        "48,204"
    )

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=metrics["r2"] * 100,
        number={"suffix": "%"},
        title={"text": "R² Score"},
        gauge={
            "axis": {"range": [0, 100]},
            "bar": {"color": "#2563EB"},
            "steps": [
                {
                    "range": [0, 50],
                    "color": "#FECACA"
                },
                {
                    "range": [50, 80],
                    "color": "#FDE68A"
                },
                {
                    "range": [80, 100],
                    "color": "#BBF7D0"
                }
            ]
        }
    ))
    st.plotly_chart(fig)
if page.endswith("About Project"):
    st.title("About TrafficVision AI")
    st.caption("Intelligent Traffic Management System")
    st.divider()

    st.subheader("Project Overview")
    st.write("TrafficVision AI is an AI-based smart traffic management system.")

    st.subheader("Project Features")
    st.markdown("""
    - Traffic Prediction
    - Smart Traffic Signals
    - Emergency Route Planning
    - Vehicle Detection
    - Video Detection
    - Model Performance
    """)

    st.subheader("Technologies Used")
    st.write("Python, Streamlit, Machine Learning, YOLO, OpenCV and Plotly")

    st.subheader("Developer Information")
    st.write("Name: Salman Zahoor")
    st.write("Program: BS Artificial Intelligence")
    st.write("University: Superior University")
    st.write("Subject: AI Lab")
    st.write("Version: 3.0")    