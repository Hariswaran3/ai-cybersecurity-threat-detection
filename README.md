# AI-Powered Cybersecurity Threat Detection

## Overview
This project demonstrates an AI-driven cybersecurity system that detects abnormal network behavior in real time using machine learning. The solution focuses on privacy-preserving analysis and scalable AI inference, making it suitable for enterprise and edge environments.

## Problem Statement
Traditional rule-based cybersecurity systems fail to detect evolving and unknown threats. There is a need for intelligent systems that can identify anomalies while maintaining data privacy and performance.

## Solution
The system uses unsupervised machine learning (Isolation Forest) to learn normal network behavior and automatically flag suspicious activities as potential cyber threats. A Flask-based dashboard visualizes detection results and risk metrics.

## Features
- AI-based anomaly detection
- Real-time threat classification
- Risk score calculation
- Privacy-first local data processing
- Visual dashboard for monitoring
- Scalable architecture for cloud and edge

## Technology Stack
- Python
- Scikit-learn
- Flask
- Pandas, NumPy

## Usage of AMD Technology
- AMD CPUs enable efficient data processing and AI model execution
- AMD GPUs can be used for accelerated AI inference in large-scale deployments
- Parallel processing improves detection speed and system scalability

## How to Run
```bash
pip install -r requirements.txt
python app.py