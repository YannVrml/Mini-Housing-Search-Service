import argparse
import json
import socket


def load_listings(path):
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def format_listing(listing):
    return (
        f"id={listing['id']};city={listing['city']};address={listing['address']};"
        f"price={listing['price']};bedrooms={listing['bedrooms']}"
    )


def parse_command(line):
    parts = line.strip().split()
    if not parts:
        return None, "empty command"
    return parts[0], parts[1:]


def parse_search_args(args):
    city = None
    max_price = None
    for item in args:
        if item.startswith("city="):
            city = item.split("=", 1)[1]
        elif item.startswith("max_price="):
            value = item.split("=", 1)[1]
            if not value.isdigit():
                return None, None, "max_price must be integer"
            max_price = int(value)
    if not city or max_price is None:
        return None, None, "missing city or max_price"
    return city, max_price, None


def handle_raw_list(listings):
    lines = [f"OK RESULT {len(listings)}"]
    for listing in listings:
        lines.append(format_listing(listing))
    lines.append("END")
    return "\n".join(lines) + "\n"


def handle_raw_search(listings, args):
    city, max_price, error = parse_search_args(args)
    if error:
        return f"ERROR {error}\n"
    filtered = [
        item
        for item in listings
        if item["city"] == city and item["price"] <= max_price
    ]
    return handle_raw_list(filtered)


def serve(host, port, data_path):
    listings = load_listings(data_path)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((host, port))
        server.listen(5)
        print(f"data_server listening on {host}:{port}")
        while True:
            conn, addr = server.accept()
            with conn:
                buffer = ""
                while True:
                    chunk = conn.recv(4096)
                    if not chunk:
                        break
                    buffer += chunk.decode("ascii", errors="ignore")
                    while "\n" in buffer:
                        line, buffer = buffer.split("\n", 1)
                        command, args = parse_command(line)
                        if not command:
                            response = "ERROR empty command\n"
                        elif command == "RAW_LIST":
                            response = handle_raw_list(listings)
                        elif command == "RAW_SEARCH":
                            response = handle_raw_search(listings, args)
                        else:
                            response = "ERROR invalid command\n"
                        conn.sendall(response.encode("ascii"))


def main():
    parser = argparse.ArgumentParser(description="Housing data server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5001)
    parser.add_argument("--data", default="listings.json")
    args = parser.parse_args()
    serve(args.host, args.port, args.data)


if __name__ == "__main__":
    main()
