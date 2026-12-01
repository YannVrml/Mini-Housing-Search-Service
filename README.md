# Mini Housing Search Service

A Python-based housing search application built using a three-tier client-server architecture, with separate components for user interaction, application logic, and data management.

The project explores service communication, caching, logging, and basic performance benchmarking.

## Architecture

The application is divided into three independent components:

- **Client (`client.py`)** - Provides a command-line interface for listing and searching housing listings.
- **Application Server (`app_server.py`)** - Handles client requests, communicates with the data server, and supports optional caching and logging.
- **Data Server (`data_server.py`)** - Manages housing listings stored in a JSON dataset.

**Request flow:**

`Client → Application Server → Data Server`

## Features

- Three-tier client-server architecture
- Housing search by city and maximum price
- Listing retrieval through a command-line interface
- Optional application-level caching
- Request logging
- Performance benchmarking through repeated search requests
- JSON-based housing dataset

## Tech Stack

**Language:** Python  
**Architecture:** Three-tier client-server  
**Data Storage:** JSON  
**Additional Features:** Caching, logging, performance benchmarking

## Getting Started

### Prerequisites

- Python 3

### 1. Start the Data Server

```bash
python3 data_server.py --host 127.0.0.1 --port 5001 --data listings.json
```

### 2. Start the Application Server

```bash
python3 app_server.py --host 127.0.0.1 --port 5000 --data-host 127.0.0.1 --data-port 5001 --cache --log app_server.log
```

### 3. Start the Client

```bash
python3 client.py --host 127.0.0.1 --port 5000
```

Start the components in this order: Data Server, Application Server, Client.

## Usage

The client supports the following commands:

| Command | Description |
|---|---|
| `LIST` | Retrieve available housing listings |
| `SEARCH city=<CityName> max_price=<Integer>` | Search listings using city and price filters |
| `PERF <iterations> SEARCH ...` | Benchmark repeated search requests |
| `QUIT` | Exit the client |

### Examples

Search for housing in Long Beach under $2,500:

```text
SEARCH city=LongBeach max_price=2500
```

Run 50 search requests for performance testing:

```text
PERF 50 SEARCH city=LongBeach max_price=2500
```

## Data Format

Housing listings are stored in `listings.json` at the project root.

Example:

```json
[
  {
    "id": 1,
    "city": "LongBeach",
    "address": "123 Ocean Blvd",
    "price": 2200,
    "bedrooms": 2
  },
  {
    "id": 2,
    "city": "LA",
    "address": "456 Sunset Blvd",
    "price": 3500,
    "bedrooms": 3
  }
]
```

## Configuration

The application server supports optional caching through the `--cache` flag.

Logging can be enabled using `--log`, with output written to the specified file, such as `app_server.log`.

## Academic Context

Developed as part of **CECS 327 - California State University, Long Beach (CSULB)** during my Computer Science exchange program.
