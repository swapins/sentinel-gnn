# PeachBot BioSentinel
![Research Status](https://img.shields.io/badge/status-experimental-orange)
![AI Model](https://img.shields.io/badge/AI-Graph%20Neural%20Networks-blue)
![Edge AI](https://img.shields.io/badge/Edge%20AI-enabled-green)
![License](https://img.shields.io/badge/license-open--research-lightgrey)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Data](https://img.shields.io/badge/data-simulated-yellow)
![Stage](https://img.shields.io/badge/project-research%20prototype-purple)
![Open Science](https://img.shields.io/badge/Open%20Science-Research%20Project-brightgreen)

### Edge AI Early Biological Threat Detection System

**PeachBot BioSentinel** is an open research platform for **early biological threat detection** using **Edge AI and Graph Neural Networks (GNNs)**.

The system analyzes **environmental, microbial, and clinical data streams** to detect **emerging disease signals before large-scale clinical outbreaks occur**.

BioSentinel is part of the **PeachBot Medi AI ecosystem**, which focuses on developing **AI-driven healthcare infrastructure for low-resource environments**.

---

# Overview

Traditional outbreak detection systems rely on **clinical diagnosis and laboratory confirmation**, which typically occur **after community transmission has already begun**.

BioSentinel proposes a **biological signal-first approach**, analyzing early indicators such as:

* wastewater pathogen signals
* environmental DNA (eDNA) traces
* symptom clusters in healthcare reports
* pathogen genomic patterns
* epidemiological indicators

These signals are modeled using **Graph Neural Networks (GNNs)** to identify **anomalous biological network behavior that may indicate emerging outbreaks**.

---
---

# ⚠️ Experimental Research System

PeachBot BioSentinel is currently an **experimental research prototype**.

The system is designed for **research and development purposes only** and is **not intended for real-world clinical or public health decision making**.

Key limitations:

• The current implementation uses **synthetic and simulated datasets** generated for experimentation.  
• The detection models have **not been validated on real epidemiological datasets**.  
• The system has **not undergone clinical validation or regulatory review**.  

BioSentinel should therefore be considered a **research framework for exploring AI-driven biosurveillance concepts**, including:

- graph-based outbreak modeling  
- environmental pathogen monitoring  
- edge AI biosurveillance systems  

Future development may include integration with **real-world epidemiological and environmental datasets**, subject to appropriate validation and ethical review.

---

# Core Research Idea

BioSentinel constructs **multi-layer biological graphs** representing relationships between biological and epidemiological entities.

### Nodes

Nodes represent entities such as:

* pathogens
* symptoms
* hospitals
* geographic regions
* environmental indicators

### Edges

Edges represent relationships such as:

* co-occurrence patterns
* transmission likelihood
* environmental correlations
* temporal associations

The resulting graph is analyzed using **Graph Neural Networks** to detect early outbreak patterns.

---

# System Architecture

```
Environmental Signals
(wastewater / eDNA)
        │
        ▼
+-----------------------+
| Data Processing Layer |
+-----------------------+
        │
        ▼
+-----------------------+
| Graph Construction    |
| (Biological Network)  |
+-----------------------+
        │
        ▼
+-----------------------+
| Graph Neural Network  |
| Outbreak Detection    |
+-----------------------+
        │
        ▼
+-----------------------+
| Anomaly Detection     |
+-----------------------+
        │
        ▼
Early Warning Alerts
```

---

# Key Features

* **Edge-first AI architecture**
* **Graph-based outbreak modeling**
* **Environmental pathogen surveillance**
* **Privacy-preserving local analysis**
* **Reproducible research pipelines**
* **Designed for low-resource healthcare environments**

---

# Repository Structure

```
peachbot-biosentinel

bio_sentinel/        Core pipeline orchestration
data/                Raw, processed, and simulated datasets
models/              Baseline machine learning models
gnn_models/          Graph Neural Network architectures
edge_runtime/        Edge device inference system
simulation/          Synthetic outbreak data generation
notebooks/           Research exploration notebooks
docs/                Scientific documentation
experiments/         Experiment configurations and results
tests/               Unit tests for reproducibility
assets/              Logos and UI assets
```

---

# Recent Updates (Control Center & Dynamic AI Pipeline)

The BioSentinel platform has been expanded into a **real-time biosurveillance control center** integrating dynamic graph AI, temporal learning, and an interactive monitoring dashboard.

### Temporal Graph Neural Network (T-GNN)

The detection engine now models **temporal outbreak dynamics**, enabling the system to learn how biological signals evolve across time.

### Heterogeneous Biosurveillance Graph

The graph now contains multiple entity types:

* Regions
* Symptoms
* Environmental signals (wastewater)
* Pathogens

This structure enables richer epidemiological modeling.

### Dynamic Event Stream Processing

BioSentinel can now process incoming biosurveillance events such as:

* symptom reports
* wastewater pathogen signals
* pathogen detection events

These events update the graph in real time.

### BioSentinel Control Center Dashboard

A new interactive monitoring interface built with Streamlit provides:

* real-time **system health metrics** (CPU, memory, temperature)
* **outbreak detection alerts**
* **graph visualization of the biosurveillance network**
* **geographic outbreak monitoring map**

### Geographic Outbreak Monitoring

Regions are displayed on a **global monitoring map** with outbreak risk indicators derived from the Graph Neural Network model.

### Architecture Overview

BioSentinel now follows the pipeline:

```
Simulation
     ↓
Event Stream
     ↓
Heterogeneous Graph
     ↓
Temporal GNN
     ↓
Detection
     ↓
Dashboard
```

This architecture supports **edge AI biosurveillance deployments on low-resource hardware such as SBC devices**.

---

# Getting Started

### 1. Clone the Repository

```
git clone https://github.com/swapins/peachbot-biosentinel.git
cd peachbot-biosentinel
```

---

### 2. Create Python Environment

```
python -m venv venv
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

---

### 3. Install Dependencies

```
pip install -r requirements.txt
```

---

# Running the Simulation

Synthetic outbreak data can be generated using the simulator:

```
python simulation/outbreak_simulator.py
```

This generates **simulated biological signals and outbreak scenarios** for experimentation.

---

# Running the Pipeline

```
python bio_sentinel/pipeline.py
```

The pipeline performs:

1. data ingestion
2. graph construction
3. outbreak prediction
4. anomaly detection

---

# Running the Dashboard

To launch the BioSentinel Control Center:

```
streamlit run bio_sentinel/dashboard.py
```

The dashboard provides:

* system health monitoring
* biosurveillance graph visualization
* outbreak alert panel
* geographic monitoring map

---

# Edge Deployment

BioSentinel is designed to run on **Single Board Computers (SBCs)** such as:

* Raspberry Pi
* NVIDIA Jetson Nano
* low-resource clinical edge devices

Edge inference enables **local biosurveillance without centralized data transfer**, preserving privacy.

See:

```
docs/edge_deployment.md
```

---

# Research Applications

BioSentinel supports research in:

* early pandemic detection
* wastewater epidemiology
* environmental pathogen monitoring
* AI-driven public health surveillance
* edge AI healthcare systems

---

# Scientific Status

BioSentinel is currently an **open research project under development** within the PeachBot Medi AI ecosystem.

The goal is to develop a **reproducible framework for graph-based biological threat detection** and support future **peer-reviewed scientific publication**.

---

# Contributing

Contributions from researchers, engineers, and public health experts are welcome.

See:

```
CONTRIBUTING.md
```

---

# License

This project is released under an **open-source research license**.

See the `LICENSE` file for details.

---

# Author

**Swapin Vidya** — Founder of the PeachBot Medi AI initiative and an independent researcher working at the intersection of artificial intelligence, bioinformatics, and edge computing for healthcare.

His work focuses on developing **open, reproducible AI systems for early biological threat detection, biosurveillance, and low-resource healthcare environments**.

The **PeachBot BioSentinel project** is part of his broader effort to build **scalable, privacy-preserving medical AI infrastructure** that can support early outbreak detection using environmental, microbial, and epidemiological data.

---

# Citation

If you use **PeachBot BioSentinel** in research, software, or publications, please cite:

```
Vidya, S. (2026). PeachBot BioSentinel: Edge AI Early Biological Threat Detection System. 
PeachBot Medi AI Research Initiative. 
GitHub repository: https://github.com/swapins/peachbot-biosentinel
```

### BibTeX

```bibtex
@software{vidya2026biosentinel,
  author       = {Swapin Vidya},
  title        = {PeachBot BioSentinel: Edge AI Early Biological Threat Detection System},
  year         = {2026},
  publisher    = {PeachBot Medi AI Research Initiative},
  url          = {https://github.com/swapins/peachbot-biosentinel},
  note         = {Open-source research software for edge-based biological threat detection}
}
```

---

# AI Assistance Disclosure

Portions of this repository may include **AI-assisted code generation and writing support** for repetitive boilerplate components, documentation structuring, and development acceleration.

All **core research concepts, system architecture, experimental design, and scientific direction originate from the author** and are manually reviewed, validated, and curated before inclusion.

AI tools are used solely as development aids and do not replace human oversight or authorship of the underlying research ideas.

---

# PeachBot Medi AI

BioSentinel is part of the **PeachBot Medi AI ecosystem**, which aims to build **AI-powered healthcare infrastructure accessible to all regions of the world**.

---
