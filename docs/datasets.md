# Datasets

## Overview

PeachBot BioSentinel is designed to analyze biological and epidemiological signals from multiple data sources. Because many real-world biosurveillance datasets have restricted access, the project includes both **synthetic simulation datasets and references to publicly available data sources**.

The dataset framework allows researchers to experiment with outbreak detection models while maintaining **reproducibility and transparency**.

---

# Dataset Structure

All datasets are stored in the `data/` directory.

```
data/
├── raw/
├── processed/
├── simulated/
└── metadata/
```

### raw/

This directory contains **original datasets obtained from external sources**.
These files should remain unchanged to preserve data integrity.

Examples may include:

* environmental microbial datasets
* epidemiological case statistics
* symptom surveillance data

---

### processed/

The processed directory contains **cleaned and transformed datasets** prepared for analysis and modeling.

Typical preprocessing steps include:

* normalization
* missing data handling
* temporal aggregation
* feature extraction

Processed data is used directly by the model pipeline.

---

### simulated/

Because real outbreak datasets are limited, BioSentinel includes a **synthetic outbreak simulation framework**.

Simulated datasets may include:

* synthetic pathogen spread patterns
* environmental signal simulations
* symptom cluster generation
* geographic transmission graphs

These datasets allow controlled testing of outbreak detection algorithms.

---

### metadata/

Metadata files describe dataset characteristics such as:

* data source
* collection methods
* variable descriptions
* preprocessing steps

Maintaining clear metadata helps ensure **reproducibility and interpretability**.

---

# Synthetic Dataset Generation

BioSentinel includes simulation modules that generate synthetic biosurveillance signals.

Simulation components include:

### Outbreak Simulator

The outbreak simulator generates synthetic pathogen spread across geographic regions.

Simulated variables may include:

* infection probability
* transmission rate
* geographic spread patterns
* temporal outbreak progression

---

### Environmental Signal Simulator

Environmental monitoring signals such as wastewater pathogen levels are simulated to model early outbreak indicators.

Simulated signals may include:

* pathogen RNA concentration trends
* environmental microbial abundance
* noise and measurement variation

---

### Synthetic Graph Generator

The synthetic graph generator constructs graph-based datasets representing relationships between entities such as:

* pathogens
* symptoms
* regions
* environmental indicators
* healthcare facilities

These graphs serve as inputs for **Graph Neural Network models**.

---

# Public Data Sources (Future Integration)

Future versions of BioSentinel may integrate publicly available datasets such as:

### Wastewater Surveillance

* global wastewater monitoring initiatives
* public pathogen sequencing datasets

### Epidemiological Data

* global infectious disease monitoring databases
* regional outbreak reporting systems

### Pathogen Genomics

* public pathogen genome repositories
* microbial surveillance databases

All external datasets must comply with **data usage policies and licensing requirements**.

---

# Data Ethics and Privacy

BioSentinel is designed with **privacy-preserving principles**.

The system focuses on **aggregated environmental and epidemiological signals** rather than individual-level health records.

Any integration of real-world datasets must ensure:

* anonymization of sensitive data
* compliance with ethical guidelines
* adherence to relevant data protection regulations

---

# Reproducibility

Reproducibility is a core principle of the project.

To support reproducibility:

* dataset preprocessing pipelines should be documented
* simulation parameters should be configurable
* experiments should reference specific dataset versions

This ensures that research results can be **replicated and verified by other researchers**.

---

# Future Dataset Development

Future improvements to the dataset framework may include:

* real wastewater monitoring datasets
* multi-region outbreak simulations
* temporal biosurveillance graphs
* synthetic pathogen mutation simulations

These datasets will support more advanced evaluation of biosurveillance models.

---

# Summary

The BioSentinel dataset framework supports **both synthetic and real-world biosurveillance data**, enabling researchers to experiment with outbreak detection models while maintaining transparency, reproducibility, and ethical data practices.
