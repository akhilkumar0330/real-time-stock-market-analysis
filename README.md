# Real-Time Stock Market Analysis System

Parallel and distributed stock analysis using React, Flask, Kafka, Spark, and MongoDB.

## Architecture

1. Data producer publishes market ticks to Kafka.
2. Spark Structured Streaming consumes ticks and computes indicators/signals.
3. Processed signals are stored in MongoDB.
4. Flask API serves latest signals to the frontend.
5. React dashboard displays near real-time updates.

## Tech Stack

- Frontend: React (Vite)
- Backend: Flask
- Streaming: Apache Kafka
- Processing: Apache Spark Structured Streaming
- Database: MongoDB

## Project Structure

- `frontend/` React dashboard
- `backend/` Flask API and services
- `spark/` Stream processing job
- `producer/` Kafka stock tick producer

## Quick Start

### 1) Start infrastructure locally (no Docker)

Install and start these services on your machine:
- Zookeeper
- Kafka broker
- MongoDB server

Default endpoints used by this project:
- Kafka: `localhost:9092`
- MongoDB: `mongodb://localhost:27017`

### 2) Backend setup

```bash
cd backend
pip install -r requirements.txt
python app.py
```

Backend runs on `http://localhost:5000`.

### 3) Frontend setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:5173`.

### 4) Spark stream job

Run with your local Spark installation:

```bash
spark-submit spark/stream_processor.py
```

### 5) Start Kafka tick producer

```bash
python producer/kafka_tick_producer.py
```

This generates mock stock ticks and publishes them to Kafka topic `stock_ticks`.

## Next Features

- Add real stock API producer (Alpha Vantage / Finnhub / Polygon)
- Add model inference service for predictions
- Add WebSocket push from Flask to React
- Add alert rules and portfolio-level analytics
