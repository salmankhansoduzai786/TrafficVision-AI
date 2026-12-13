import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import joblib
from pathlib import Path
from datetime import date
from PIL import Image
from city_analytics import CITIES, city_profile, city_hourly_forecast, city_comparison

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
    background: #EAF0F8;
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
    border-radius: 22px;
    box-shadow: 0 15px 35px #0F172A30;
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
    box-shadow: 0 10px 30px #0F172A12;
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

/* TrafficVision 4.1 premium dashboard */
.stApp {background:linear-gradient(160deg,#EEF4FB 0%,#F8FAFC 65%,#E9F3FF 100%)}
.block-container {max-width:1450px;padding-top:1.35rem}
.tv-hero{background:radial-gradient(circle at 88% 5%,rgba(56,189,248,.24),transparent 35%),linear-gradient(115deg,#08162E,#102D58 65%,#164783);padding:36px 40px;border-radius:24px;color:white;box-shadow:0 16px 36px rgba(15,23,42,.16);margin-bottom:20px}
.tv-hero h1{font-size:clamp(1.65rem,3vw,2.55rem);letter-spacing:-.045em;color:#fff;margin:13px 0 9px;font-weight:800}
.tv-hero p{color:#B9D4F1;font-size:1rem;margin:0}
.tv-eyebrow{font-size:.7rem;font-weight:800;letter-spacing:.18em;color:#7DD3FC}
.tv-pill{float:right;color:#A7F3D0;letter-spacing:.06em;border:1px solid rgba(167,243,208,.4);border-radius:50px;padding:5px 12px}
[data-testid="stMetric"]{border-radius:18px;border:1px solid #DDE8F4;background:linear-gradient(145deg,#fff,#F4F9FF);box-shadow:0 7px 20px rgba(19,46,89,.07);min-height:138px}
[data-testid="stMetricLabel"]{font-size:.78rem;letter-spacing:.045em;font-weight:750}
[data-testid="stMetricValue"]{font-size:1.85rem;font-weight:800}
.tv-module{background:#fff;border:1px solid #E1EAF4;border-radius:17px;padding:21px 20px;min-height:166px;margin-bottom:16px;box-shadow:0 7px 22px rgba(18,44,85,.06)}
.tv-module b{font-size:1.02rem;color:#0B2545}
.tv-module p{font-size:.85rem;color:#526780;line-height:1.55;margin-top:9px}
.tv-icon{font-size:1.6rem;margin-bottom:8px}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#071426,#112C53)}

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
    fig.update_layout(font_family="Arial", hovermode="x unified", colorway=["#06b6d4", "#6366f1", "#f59e0b", "#10b981"])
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
        "🇵🇰 Pakistan City Analytics",
        "ℹ️ About Project"
    ]
)

st.sidebar.divider()
st.sidebar.success("ML Metrics Loaded")
st.sidebar.caption("Artificial Intelligence Lab")
st.sidebar.caption("TrafficVision AI | Version 4.0")
st.sidebar.divider()
selected_city = st.sidebar.selectbox("🇵🇰 Pakistan city (simulation)", CITIES)
st.sidebar.caption("City adjustments are illustrative, not live Pakistani traffic measurements.")


# =========================
# DASHBOARD
# =========================

if page == "🏠 Dashboard":
    st.markdown("""<div class="tv-hero"><div class="tv-eyebrow">TRAFFICVISION / INTELLIGENCE PLATFORM <span class="tv-pill">● DEMO MODE</span></div><h1>Smart Mobility Command Center</h1><p>Pakistan city scenarios · AI traffic forecasting · intelligent intersection operations</p></div>""", unsafe_allow_html=True)
    st.caption(f"📍 {selected_city}  •  Educational scenario using a US-trained model. Not live Pakistani traffic observations.")
    volumes = city_hourly_forecast(selected_city, day=0, month=11, temp=25)
    hours = list(range(24))
    peak = max(volumes)
    avg = sum(volumes) / len(volumes)
    peak_hour = volumes.index(peak)
    status = "Heavy" if peak >= 4000 else "Moderate" if peak >= 2000 else "Low"
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("SCENARIO PEAK", f"{peak:,}", "vehicles / hour")
    c2.metric("AVERAGE FLOW", f"{avg:,.0f}", "vehicles / hour")
    c3.metric("PEAK WINDOW", f"{peak_hour:02d}:00", "scenario hour")
    c4.metric("MODEL R²", f"{metrics['r2']*100:.2f}%", "US baseline test")
    st.markdown("### Traffic intelligence overview")
    left,right = st.columns([1.8,1])
    with left:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=hours,y=volumes,mode="lines",fill="tozeroy",name="Illustrative flow",line=dict(color="#38BDF8",width=4,shape="spline"),fillcolor="rgba(56,189,248,.16)",hovertemplate="%{x}:00<br>%{y:,.0f} vehicles/hr<extra></extra>"))
        fig.add_vline(x=peak_hour,line_dash="dot",line_color="#F59E0B",opacity=.8)
        fig.update_layout(title=f"{selected_city} · 24-hour traffic scenario",height=375,xaxis=dict(title="Hour of day",dtick=3,gridcolor="#E2E8F0"),yaxis=dict(title="Illustrative vehicles / hour",gridcolor="#E2E8F0"),showlegend=False)
        chart(fig)
    with right:
        fig=go.Figure(go.Indicator(mode="gauge+number",value=round(peak),title={"text":"Peak traffic load (scenario)"},gauge={"axis":{"range":[0,max(8000,int(peak*1.25))]},"bar":{"color":"#2563EB"},"steps":[{"range":[0,2000],"color":"#D1FAE5"},{"range":[2000,4000],"color":"#FEF3C7"},{"range":[4000,max(8000,int(peak*1.25))],"color":"#FEE2E2"}]}))
        fig.update_layout(height=375)
        chart(fig)
    st.markdown("### Nationwide city comparison")
    df_cities=pd.DataFrame(city_comparison()).sort_values("Illustrative volume",ascending=True)
    fig=px.bar(df_cities,x="Illustrative volume",y="City",orientation="h",color="Congestion",color_discrete_map={"Low":"#10B981","Moderate":"#F59E0B","Heavy":"#F43F5E"},hover_data={"Illustrative volume":":,"},labels={"Illustrative volume":"Scenario vehicles / hour"})
    fig.update_layout(height=475,legend_title_text="Scenario level",yaxis_title=None)
    chart(fig)
    st.markdown("### System capabilities")
    a,b,c=st.columns(3)
    with a:
        st.markdown('<div class="tv-module"><div class="tv-icon">📈</div><b>AI Traffic Prediction</b><p>Hourly demand forecasting and city scenario comparisons.</p></div>',unsafe_allow_html=True)
        st.markdown('<div class="tv-module"><div class="tv-icon">🚑</div><b>Emergency Routing</b><p>Compare BFS, DFS and A* routes on a demonstration network.</p></div>',unsafe_allow_html=True)
    with b:
        st.markdown('<div class="tv-module"><div class="tv-icon">🚦</div><b>Adaptive Smart Signals</b><p>Visual intersection simulation and adaptive timing decisions.</p></div>',unsafe_allow_html=True)
        st.markdown('<div class="tv-module"><div class="tv-icon">📷</div><b>Vehicle Detection</b><p>Image-based vehicle identification with the supplied model.</p></div>',unsafe_allow_html=True)
    with c:
        st.markdown('<div class="tv-module"><div class="tv-icon">🎥</div><b>Video Analytics</b><p>Analyze traffic videos and detected vehicle classes.</p></div>',unsafe_allow_html=True)
        st.markdown('<div class="tv-module"><div class="tv-icon">📊</div><b>Model Evaluation</b><p>Inspect held-out test results from the Python ML pipeline.</p></div>',unsafe_allow_html=True)
    st.caption("Methodology: 7 compulsory ML stages are implemented in backend Python files, not shown as a frontend workflow page. City volumes are illustrative, not observed local counts.")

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

        baseline_volume = volume
        volume = round(volume * city_profile(selected_city)["scenario_factor"])
        st.caption(f"Illustrative {selected_city} scenario based on a US-trained model baseline ({baseline_volume:,} vehicles/hour); NOT a locally validated forecast.")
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

    st.caption(f"Intersection simulation for {selected_city} — animated demo, not a live CCTV feed.")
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


elif page == "🇵🇰 Pakistan City Analytics":
    hero("Pakistan Smart City Intelligence", "12 cities · interactive scenario analytics · educational simulation")
    st.warning("City traffic volumes below are illustrative scenarios derived from a US-trained baseline, NOT measured or real-time Pakistani city data.")
    rows = city_comparison()
    df_cities = pd.DataFrame(rows)
    st.subheader("City scenario comparison")
    fig = px.bar(df_cities.sort_values("Illustrative volume"), x="Illustrative volume", y="City", orientation="h", color="Congestion", color_discrete_map={"Low":"#10b981","Moderate":"#f59e0b","Heavy":"#ef4444"}, title="Illustrative vehicles/hour (not real-world counts)")
    fig.update_layout(height=540)
    chart(fig)
    st.subheader(f"{selected_city} · 24-hour scenario")
    forecast = city_hourly_forecast(selected_city)
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=list(range(24)), y=forecast, mode="lines+markers", fill="tozeroy", line=dict(color="#06b6d4", width=3), name="Scenario"))
    fig2.update_layout(xaxis_title="Hour", yaxis_title="Illustrative vehicles/hour")
    chart(fig2)
    st.dataframe(df_cities, use_container_width=True, hide_index=True)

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