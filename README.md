# Tracksy Data Platform 

![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Apache Airflow](https://img.shields.io/badge/Airflow-017CEE?style=for-the-badge&logo=Apache%20Airflow&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)
![Metabase](https://img.shields.io/badge/Metabase-509EE3?style=for-the-badge&logo=metabase&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

## Overview
Tracksy is an end-to-end data engineering platform that seamlessly integrates real-time data ingestion with scheduled batch processing. Built with a containerized microservices architecture, this project demonstrates modern ETL (Extract, Transform, Load) orchestration, automated messaging integrations, and interactive data visualization.

**Author:** Vallen

## Architecture & Tech Stack

The platform is divided into two main processing pipelines running inside isolated Docker containers:

1. **Real-Time Pipeline (Event-Driven)**
   * **n8n:** Captures incoming data via Webhooks, filters payloads, and routes them.
   * **Telegram API:** Sends automated real-time alerts based on specific data triggers.
   * **PostgreSQL:** Acts as the central data warehouse storing all cleaned records.
   * **Metabase:** Connects to PostgreSQL to generate real-time bar charts and business intelligence dashboards.

2. **Batch Processing Pipeline (Scheduled)**
   * **Apache Airflow:** Orchestrates complex, long-running ETL workflows. 
   * Configured with separate `Webserver` and `Scheduler` containers utilizing `SequentialExecutor` to ensure lightweight and stable background processing.

## ⚙️ Prerequisites
* [Docker](https://www.docker.com/) and Docker Compose installed on your machine.
* Git installed.

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone [https://github.com/yourusername/tracksy-data-platform.git](https://github.com/yourusername/tracksy-data-platform.git)
cd tracksy-data-platform