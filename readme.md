# Crypto ETL Pipeline

## Project Overview

This project extracts cryptocurrency market data from the CoinGecko API, transforms it using Pandas, and loads it into PostgreSQL using Apache Airflow.

## Tech Stack

- Python
- Apache Airflow
- Docker
- PostgreSQL
- Pandas
- Requests
- psycopg2

## Architecture

CoinGecko API
↓
Extract
↓
Transform
↓
Load
↓
PostgreSQL

## Features

- Daily Airflow DAG
- Dockerized setup
- PostgreSQL storage
- Logging
- Error handling

## Run Locally

```bash
docker compose up -d