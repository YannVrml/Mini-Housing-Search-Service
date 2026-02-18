# CECS 327 Assignment 1: Mini Housing Search Service

## Group 8

Yann Vermeulen
Jonathan Corona
Luke Nguyen

## Overview

Three-tier housing search service with a client, application server, and data server.

## Files

- client.py
- app_server.py
- data_server.py
- listings.json

## Start Order

1. Data Server
2. Application Server
3. Client

## Commands

Data Server:

```
python3 data_server.py --host 127.0.0.1 --port 5001 --data listings.json
```

Application Server:

```
python3 app_server.py --host 127.0.0.1 --port 5000 --data-host 127.0.0.1 --data-port 5001 --cache --log app_server.log
```

Client:

```
python3 client.py --host 127.0.0.1 --port 5000
```

## Client Usage

Commands:

- LIST
- SEARCH city=<CityName> max_price=<Integer>
- QUIT
- PERF <iterations> SEARCH city=<CityName> max_price=<Integer>

Example:

```
SEARCH city=LongBeach max_price=2500
PERF 50 SEARCH city=LongBeach max_price=2500
```

## Data Format (listings.json)

Create a `listings.json` file with the following structure. This file should be in the root directory:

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
  },
  {
    "id": 3,
    "city": "LongBeach",
    "address": "789 Pacific Ave",
    "price": 1800,
    "bedrooms": 1
  },
  {
    "id": 4,
    "city": "LongBeach",
    "address": "999 Pine Ave",
    "price": 2400,
    "bedrooms": 3
  },
  {
    "id": 5,
    "city": "LA",
    "address": "321 Hollywood Lane",
    "price": 4000,
    "bedrooms": 4
  },
  {
    "id": 6,
    "city": "Venice",
    "address": "654 Beach Street",
    "price": 3200,
    "bedrooms": 2
  },
  {
    "id": 7,
    "city": "Santa Monica",
    "address": "987 Ocean Park Blvd",
    "price": 3800,
    "bedrooms": 3
  },
  {
    "id": 8,
    "city": "LongBeach",
    "address": "147 Harbor Dr",
    "price": 2100,
    "bedrooms": 2
  },
  {
    "id": 9,
    "city": "LA",
    "address": "258 Downtown Ave",
    "price": 2900,
    "bedrooms": 2
  },
  {
    "id": 10,
    "city": "Venice",
    "address": "369 Ocean Front Walk",
    "price": 2600,
    "bedrooms": 1
  },
  {
    "id": 11,
    "city": "Santa Monica",
    "address": "741 Main Street",
    "price": 3100,
    "bedrooms": 2
  },
  {
    "id": 12,
    "city": "LongBeach",
    "address": "852 Seaside Ln",
    "price": 2500,
    "bedrooms": 3
  },
  {
    "id": 13,
    "city": "LA",
    "address": "963 Central Ave",
    "price": 2700,
    "bedrooms": 2
  },
  {
    "id": 14,
    "city": "Venice",
    "address": "159 Abbot Kinney Blvd",
    "price": 3400,
    "bedrooms": 3
  },
  {
    "id": 15,
    "city": "Santa Monica",
    "address": "357 Wilshire Blvd",
    "price": 3600,
    "bedrooms": 3
  },
  {
    "id": 16,
    "city": "LongBeach",
    "address": "456 Bay Shore Dr",
    "price": 2300,
    "bedrooms": 2
  },
  {
    "id": 17,
    "city": "LA",
    "address": "789 Olive Street",
    "price": 3100,
    "bedrooms": 2
  },
  {
    "id": 18,
    "city": "Venice",
    "address": "246 Rose Ave",
    "price": 2800,
    "bedrooms": 2
  },
  {
    "id": 19,
    "city": "Santa Monica",
    "address": "135 2nd Avenue",
    "price": 3300,
    "bedrooms": 2
  },
  {
    "id": 20,
    "city": "LongBeach",
    "address": "910 Island Ave",
    "price": 1950,
    "bedrooms": 1
  }
]
```

## Notes

- The cache is enabled with `--cache` on app_server.py.
- Logs are written to app_server.log.
