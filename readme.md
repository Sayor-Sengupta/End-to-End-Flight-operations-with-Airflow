# ✈️ End-to-End Flight Operations Pipeline (Airflow Practice Project)

## 📌 Overview

This project is a **practice implementation of Apache Airflow** to understand how real-world data pipelines are built and orchestrated. It demonstrates a simple **Medallion Architecture (Bronze → Silver → Gold)** using flight data from a public API.

⚠️ **Note:** This project is created purely for **learning and practice purposes** to explore Airflow concepts, Docker setup, and pipeline orchestration. It is not intended for production use.

---

## 🧠 Project Objective

- Learn how to build and manage workflows using **Apache Airflow**
- Understand **task dependencies and scheduling**
- Implement a basic **data pipeline architecture**
- Work with **Docker-based Airflow environment**

---

## ⚙️ Tech Stack

- **Apache Airflow**
- **Python**
- **Docker & Docker Compose**
- **Pandas**
- **OpenSky Flight API**

---

## 🏗️ Pipeline Architecture

```
        ┌──────────────┐
        │  OpenSky API │
        └──────┬───────┘
               │
        ┌──────▼───────┐
        │   Bronze     │  (Raw JSON Data)
        └──────┬───────┘
               │
        ┌──────▼───────┐
        │   Silver     │  (Cleaned & Structured Data)
        └──────┬───────┘
               │
        ┌──────▼───────┐
        │    Gold      │  (Aggregated Data - Optional)
        └──────────────┘
```

---

## 🔄 Pipeline Flow

### 🟤 Bronze Layer

- Fetches raw flight data from OpenSky API
- Stores data as JSON files

### ⚪ Silver Layer

- Cleans and processes raw data
- Converts into structured CSV format

### 🟡 Gold Layer (Optional)

- Performs aggregation or analysis on processed data

---

## 📂 Project Structure

```
flight-operations/
│
├── dags/
│   └── flight_pipeline.py
│
├── scripts/
│   ├── bronze_inject.py
│   ├── silver_transform.py
│   └── gold_aggregate.py
│
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── docker-compose.yml
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Sayor-Sengupta/End-to-End-Flight-operations-with-Airflow.git
cd End-to-End-Flight-operations-with-Airflow
```

### 2️⃣ Start Airflow with Docker

```bash
docker compose up --build
```

### 3️⃣ Access Airflow UI

```
http://localhost:8084
```

### 4️⃣ Trigger DAG

- Open Airflow UI
- Enable the DAG
- Trigger manually or wait for scheduler

---

## 🧪 Key Learnings

- Understanding Airflow DAG structure
- Using `PythonOperator`
- Passing data between tasks using **XCom**
- Managing dependencies between tasks
- Running Airflow inside Docker
