import argparse
import socket
import time


def recv_response(sock):
    data = ""
    while True:
        chunk = sock.recv(4096)
        if not chunk:
            break
        data += chunk.decode("ascii", errors="ignore")
        if data.startswith("ERROR"):
            break
        if data.endswith("END\n"):
            break
    return data


def print_results(raw):
    lines = [line for line in raw.split("\n") if line]
    if not lines:
        print("No response")
        return
    if lines[0].startswith("ERROR"):
        print(lines[0])
        return
    if not lines[0].startswith("OK RESULT"):
        print("ERROR invalid response")
        return
    rows = []
    for line in lines[1:]:
        if line == "END":
            break
        fields = {}
        for part in line.split(";"):
            if "=" in part:
                key, value = part.split("=", 1)
                fields[key] = value
        rows.append(fields)
    if not rows:
        print("No results")
        return
    header = f"{'ID':<4} {'CITY':<12} {'PRICE':<6} {'BEDS':<4} ADDRESS"
    print(header)
    print("-" * len(header))
    for row in rows:
        print(
            f"{row.get('id', ''):<4} {row.get('city', ''):<12} "
            f"{row.get('price', ''):<6} {row.get('bedrooms', ''):<4} "
            f"{row.get('address', '')}"
        )


def menu():
    print("Commands: LIST | SEARCH | QUIT | PERF")
    print("SEARCH format: SEARCH city=<CityName> max_price=<Integer>")


def run_perf(sock, command, iterations):
    start = time.time()
    for _ in range(iterations):
        sock.sendall((command + "\n").encode("ascii"))
        recv_response(sock)
    end = time.time()
    total = end - start
    avg = total / iterations if iterations else 0
    print(f"Total: {total:.4f}s | Avg: {avg:.6f}s")


def main():
    parser = argparse.ArgumentParser(description="Housing client")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    args = parser.parse_args()

    with socket.create_connection((args.host, args.port)) as sock:
        menu()
        while True:
            line = input("> ").strip()
            if not line:
                continue
            upper = line.upper()
            if upper == "QUIT":
                sock.sendall(b"QUIT\n")
                recv_response(sock)
                print("Goodbye")
                break
            if upper == "LIST":
                sock.sendall(b"LIST\n")
                print_results(recv_response(sock))
                continue
            if upper.startswith("SEARCH "):
                sock.sendall((line + "\n").encode("ascii"))
                print_results(recv_response(sock))
                continue
            if upper.startswith("PERF "):
                parts = line.split()
                if len(parts) < 3:
                    print("Usage: PERF <iterations> <SEARCH command>")
                    continue
                try:
                    iterations = int(parts[1])
                except ValueError:
                    print("Iterations must be integer")
                    continue
                command = " ".join(parts[2:])
                run_perf(sock, command, iterations)
                continue
            print("Unknown command")


if __name__ == "__main__":
    main()
