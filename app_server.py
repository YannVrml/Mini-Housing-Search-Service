import argparse
import socket
import time


def format_listing(listing):
    return (
        f"id={listing['id']};city={listing['city']};address={listing['address']};"
        f"price={listing['price']};bedrooms={listing['bedrooms']}"
    )


def parse_listing_line(line):
    fields = {}
    for part in line.split(";"):
        if "=" not in part:
            continue
        key, value = part.split("=", 1)
        fields[key] = value
    if not fields:
        return None
    return {
        "id": int(fields.get("id", 0)),
        "city": fields.get("city", ""),
        "address": fields.get("address", ""),
        "price": int(fields.get("price", 0)),
        "bedrooms": int(fields.get("bedrooms", 0)),
    }


def parse_command(line):
    parts = line.strip().split()
    if not parts:
        return None, []
    return parts[0], parts[1:]


def log_line(path, text):
    stamp = time.strftime("%Y-%m-%d %H:%M:%S")
    safe = text.replace("\n", "\\n")
    with open(path, "a", encoding="ascii") as handle:
        handle.write(f"[{stamp}] {safe}\n")


def forward_to_data_server(host, port, command):
    with socket.create_connection((host, port), timeout=5) as sock:
        sock.sendall((command + "\n").encode("ascii"))
        data = ""
        while True:
            chunk = sock.recv(4096)
            if not chunk:
                break
            data += chunk.decode("ascii", errors="ignore")
            if data.endswith("END\n") or data.startswith("ERROR"):
                break
    return data


def parse_data_response(raw):
    lines = [line for line in raw.split("\n") if line]
    if not lines:
        return "ERROR empty response\n", []
    if lines[0].startswith("ERROR"):
        return lines[0] + "\n", []
    if not lines[0].startswith("OK RESULT"):
        return "ERROR invalid response\n", []
    listings = []
    for line in lines[1:]:
        if line == "END":
            break
        parsed = parse_listing_line(line)
        if parsed:
            listings.append(parsed)
    return None, listings


def rank_listings(listings):
    return sorted(listings, key=lambda item: (item["price"], -item["bedrooms"]))


def build_response(listings):
    lines = [f"OK RESULT {len(listings)}"]
    for listing in listings:
        lines.append(format_listing(listing))
    lines.append("END")
    return "\n".join(lines) + "\n"


def handle_client(conn, addr, data_host, data_port, cache, cache_enabled, log_path):
    buffer = ""
    with conn:
        while True:
            chunk = conn.recv(4096)
            if not chunk:
                break
            buffer += chunk.decode("ascii", errors="ignore")
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                if not line:
                    conn.sendall(b"ERROR empty command\n")
                    continue
                log_line(log_path, f"REQ {addr} {line}")
                command, args = parse_command(line)
                if command == "QUIT":
                    conn.sendall(b"OK RESULT 0\nEND\n")
                    log_line(log_path, f"RESP {addr} OK RESULT 0 END")
                    return
                if command in {"LIST", "SEARCH"}:
                    cache_key = line
                    if cache_enabled and cache_key in cache:
                        response = cache[cache_key]
                    else:
                        if command == "LIST":
                            data_command = "RAW_LIST"
                        else:
                            data_command = "RAW_SEARCH " + " ".join(args)
                        raw = forward_to_data_server(data_host, data_port, data_command)
                        error, listings = parse_data_response(raw)
                        if error:
                            response = error
                        else:
                            response = build_response(rank_listings(listings))
                        if cache_enabled:
                            cache[cache_key] = response
                    conn.sendall(response.encode("ascii"))
                    log_line(log_path, f"RESP {addr} {response.strip()}")
                else:
                    response = "ERROR invalid command\n"
                    conn.sendall(response.encode("ascii"))
                    log_line(log_path, f"RESP {addr} {response.strip()}")


def serve(host, port, data_host, data_port, cache_enabled, log_path):
    cache = {} if cache_enabled else {}
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen(5)
        print(f"app_server listening on {host}:{port}")
        while True:
            conn, addr = server.accept()
            handle_client(conn, addr, data_host, data_port, cache, cache_enabled, log_path)


def main():
    parser = argparse.ArgumentParser(description="Housing app server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    parser.add_argument("--data-host", default="127.0.0.1")
    parser.add_argument("--data-port", type=int, default=5001)
    parser.add_argument("--cache", action="store_true")
    parser.add_argument("--log", default="app_server.log")
    args = parser.parse_args()
    serve(
        args.host,
        args.port,
        args.data_host,
        args.data_port,
        args.cache,
        args.log,
    )


if __name__ == "__main__":
    main()
