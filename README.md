# India Digital Payments Analytics

## 1. Project Overview

This project analyses digital payment activity across India using the publicly available PhonePe Pulse dataset.

The goal is to understand how digital payment activity has changed over time, compare geographical performance, and identify the most common transaction categories.

The project implements a data pipeline using a Bronze, Silver and Gold architecture and presents the results through an interactive Streamlit dashboard.

## 2. Business Questions

- How has digital payment activity grown across India?
- Which states and union territories have the highest transaction activity?
- Which transaction categories contribute most to payment activity?
- How has transaction value changed over time?
- What trends can be observed across quarterly reporting periods?

## 3. Dataset

**Source:** [PhonePe Pulse – GitHub](https://github.com/PhonePe/pulse)

- Geography: India
- Period: 2018–2026
- Frequency: Quarterly
- Geographic coverage: 36 states and union territories
- Data format: JSON, converted into CSV

Two datasets are used:

1. State-level transaction data: transaction count and transaction amount.
2. Aggregated transaction category data: transaction counts by category, including Retail, P2P and Utility.

**Important:** The dataset contains aggregated payment statistics, not individual transaction records.

## 4. Technology Stack

- Python
- Pandas
- Streamlit
- Plotly
- JSON and CSV
- Git and GitHub

## 5. Data Architecture

The project follows the Medallion Architecture.

### Bronze Layer
Stores the original PhonePe Pulse JSON files without modifying the source data.

### Silver Layer
Converts JSON files into structured CSV datasets and prepares the data for analysis.

Outputs:
