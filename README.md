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

## Notes

- The cache is enabled with `--cache` on app_server.py.
- Logs are written to app_server.log.
