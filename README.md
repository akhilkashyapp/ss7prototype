# SS7 Anomaly Detection Prototype

This repository contains a lightweight Python prototype designed to explore how anomaly-detection techniques respond to irregularities in **synthetic SS7-like signaling traffic**. The goal is to bridge theoretical insights from SS7 security research with a practical demonstration that can be executed locally without access to proprietary telecom datasets.

The prototype simulates signaling behavior, extracts basic traffic features, and applies both statistical and machine-learning-based anomaly detectors. While simplified, this model highlights why SS7 remains difficult to secure and why hybrid detection strategies are often recommended.

---

## 1. Project Structure

The project consists of four Python files, each responsible for one step in the detection pipeline:

### **`traffic_generator.py`**
Generates synthetic SS7-like messages such as:
- `UPDATE_LOCATION`
- `ROUTING_INFO`
- `ATI_REQUEST`
- `AUTH_REQUEST`

It also injects occasional bursts of `ATI_REQUEST` messages to mimic suspicious behavior like location-tracking or probing.

### **`feature_extraction.py`**
Computes lightweight behavioral features, including:
- Inter-arrival times between messages  
- Rolling counts of `ATI_REQUEST` messages  
- Short-window message rates  

These features help the detectors identify irregular signaling patterns.

### **`detectors.py`**
Contains two detection methods:
- A **statistical detector** based on rolling averages and thresholds  
- An **Isolation Forest detector**, which identifies outlier patterns using unsupervised machine learning  

### **`main.py`**
Coordinates the full workflow:
1. Generates synthetic traffic  
2. Extracts features  
3. Runs both detectors  
4. Prints a summary of detected anomalies  

---

## 2. Installation

Ensure Python 3.8 or later is installed.

Install required libraries:

```bash
pip install pandas numpy scikit-learn
```

## 2. Running

```bash
python main.py