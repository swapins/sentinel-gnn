"""
PeachBot BioSentinel
Biosurveillance Control Center Dashboard

Features
- System monitoring
- Biosurveillance graph
- Geographic outbreak map
- Alert detection

Author: Swapin Vidya
"""

import sys
import os
import time
import random

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import torch
import psutil
import pandas as pd
import plotly.express as px

from simulation.synthetic_graph_generator import generate_graph
from bio_sentinel.feature_builder import build_node_features
from gnn_models.gnn_architecture import create_model


# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="PeachBot BioSentinel Control Center",
    layout="wide"
)

# ---------------------------------------------------
# LOGO PATHS
# ---------------------------------------------------

logo_path = os.path.join(os.path.dirname(__file__), "..", "assets", "peachbot.png")
logo_path_full = os.path.join(os.path.dirname(__file__), "..", "assets", "peachbot_logo.png")


# ---------------------------------------------------
# HEADER
# ---------------------------------------------------

header1, header2 = st.columns([1, 6])

with header1:
    if os.path.exists(logo_path):
        st.image(logo_path, width=120)

with header2:
    st.title("PeachBot BioSentinel Control Center")
    st.markdown(
        "Edge AI Biosurveillance Platform — Graph Neural Networks for Early Biological Threat Detection"
    )


# ---------------------------------------------------
# SYSTEM METRICS
# ---------------------------------------------------

def get_system_metrics():

    cpu = psutil.cpu_percent()

    memory = psutil.virtual_memory().percent

    try:
        temps = psutil.sensors_temperatures()
        cpu_temp = temps[list(temps.keys())[0]][0].current
    except:
        cpu_temp = "N/A"

    return cpu, memory, cpu_temp


cpu, mem, temp = get_system_metrics()

m1, m2, m3 = st.columns(3)

m1.metric("CPU Usage", f"{cpu}%")
m2.metric("Memory Usage", f"{mem}%")
m3.metric("CPU Temp", f"{temp}")

st.divider()


# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

if os.path.exists(logo_path_full):
    st.sidebar.image(logo_path_full, width=200)

st.sidebar.header("BioSentinel Controls")

run_detection = st.sidebar.button("Run Outbreak Detection")

threshold = st.sidebar.slider("Alert Threshold", 0.0, 1.0, 0.7)

auto_refresh = st.sidebar.checkbox("Auto Refresh System Metrics")


# ---------------------------------------------------
# GRAPH UTILITIES
# ---------------------------------------------------

def graph_to_tensors(graph):

    nodes = list(graph.nodes)

    node_index = {node: i for i, node in enumerate(nodes)}

    adjacency = torch.zeros((len(nodes), len(nodes)))

    for edge in graph.edges:

        i = node_index[edge[0]]
        j = node_index[edge[1]]

        adjacency[i][j] = 1
        adjacency[j][i] = 1

    features = build_node_features(graph)

    return features, adjacency, nodes


def run_model():

    graph = generate_graph()

    features, adjacency, nodes = graph_to_tensors(graph)

    model = create_model()

    model.load_state_dict(torch.load("models/biosentinel_gnn.pt"))

    model.eval()

    with torch.no_grad():

        x_seq = features.unsqueeze(0).repeat(5, 1, 1)

        output = model(x_seq, adjacency)

        scores = torch.sigmoid(output)

    alerts = []

    for i, score in enumerate(scores):

        if score.item() > threshold:

            alerts.append((nodes[i], score.item()))

    return graph, alerts


# ---------------------------------------------------
# MAP DATA (SIMULATED)
# ---------------------------------------------------

def generate_region_map():

    regions = []

    for i in range(10):

        regions.append({
            "region": f"Region_{i}",
            "lat": random.uniform(-60, 60),
            "lon": random.uniform(-120, 120),
            "risk": random.uniform(0, 1)
        })

    return pd.DataFrame(regions)


# ---------------------------------------------------
# MAIN PANEL
# ---------------------------------------------------

if run_detection:

    graph, alerts = run_model()

    stats1, stats2 = st.columns(2)

    stats1.metric("Graph Nodes", graph.number_of_nodes())
    stats2.metric("Graph Edges", graph.number_of_edges())

    st.divider()

    col1, col2 = st.columns([2, 1])

    # GRAPH
    with col1:

        st.subheader("Biosurveillance Graph")

        fig, ax = plt.subplots(figsize=(8, 6))

        pos = nx.spring_layout(graph)

        nx.draw(
            graph,
            pos,
            node_size=40,
            node_color="skyblue",
            edge_color="gray",
            with_labels=False,
            ax=ax
        )

        st.pyplot(fig)

    # ALERT PANEL
    with col2:

        st.subheader("Detected Alerts")

        if alerts:

            for node, score in alerts[:20]:

                st.error(f"{node} | risk score {score:.3f}")

        else:

            st.success("No outbreak signals detected")

    st.divider()

    # ---------------------------------------------------
    # GEOGRAPHIC MAP
    # ---------------------------------------------------

    st.subheader("Global Biosurveillance Map")

    df = generate_region_map()

    fig = px.scatter_geo(
        df,
        lat="lat",
        lon="lon",
        color="risk",
        size="risk",
        hover_name="region",
        projection="natural earth",
        color_continuous_scale="RdYlGn_r"
    )

    st.plotly_chart(fig, use_container_width=True)

else:

    st.info("Click 'Run Outbreak Detection' in the sidebar to start analysis.")


# ---------------------------------------------------
# AUTO REFRESH
# ---------------------------------------------------

if auto_refresh:

    time.sleep(3)

    st.rerun()