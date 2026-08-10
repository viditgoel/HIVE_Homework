#!/usr/bin/env python3

import os
import time
import psutil

from http.server import BaseHTTPRequestHandler, HTTPServer


HOST = "0.0.0.0"
PORT = int(os.getenv("PORT", "9100"))


def get_metrics():
    cpu_percent = psutil.cpu_percent(interval=0.2)
    memory = psutil.virtual_memory()
    disk = psutil.disk_usage("/")

    return f"""# HELP system_cpu_percent Current CPU utilization percentage.
# TYPE system_cpu_percent gauge
system_cpu_percent {cpu_percent}

# HELP system_memory_percent Current memory utilization percentage.
# TYPE system_memory_percent gauge
system_memory_percent {memory.percent}

# HELP system_memory_used_bytes Current memory used in bytes.
# TYPE system_memory_used_bytes gauge
system_memory_used_bytes {memory.used}

# HELP system_memory_available_bytes Current available memory in bytes.
# TYPE system_memory_available_bytes gauge
system_memory_available_bytes {memory.available}

# HELP system_disk_percent Current root filesystem utilization percentage.
# TYPE system_disk_percent gauge
system_disk_percent {disk.percent}

# HELP system_disk_used_bytes Current root filesystem usage in bytes.
# TYPE system_disk_used_bytes gauge
system_disk_used_bytes {disk.used}

# HELP system_disk_free_bytes Current root filesystem free space in bytes.
# TYPE system_disk_free_bytes gauge
system_disk_free_bytes {disk.free}

# HELP scraper_uptime_seconds Scraper process uptime in seconds.
# TYPE scraper_uptime_seconds gauge
scraper_uptime_seconds {time.monotonic() - START_TIME:.2f}
"""


START_TIME = time.monotonic()


class MetricsHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path in ("/metrics", "/health"):
            if self.path == "/metrics":
                response = get_metrics()
                self.send_response(200)
                self.send_header("Content-Type", "text/plain; version=0.0.4")
            else:
                response = "OK\n"
                self.send_response(200)
                self.send_header("Content-Type", "text/plain")

            self.send_header("Content-Length", str(len(response.encode())))
            self.end_headers()
            self.wfile.write(response.encode())
            return

        self.send_response(404)
        self.end_headers()

    def log_message(self, format, *args):
        print(format % args)


if __name__ == "__main__":
    server = HTTPServer((HOST, PORT), MetricsHandler)

    print(f"Metrics scraper listening on {HOST}:{PORT}")

    server.serve_forever()
