import http.server
import socketserver
import subprocess
import time
import sys
import signal

PORT = 8001
Handler = http.server.SimpleHTTPRequestHandler

# Start ngrok
print("[*] Starting ngrok tunnel...")
ngrok = subprocess.Popen(
    ["ngrok", "http", str(PORT)],
    stdout=subprocess.DEVNULL,
    stderr=subprocess.DEVNULL
)

# Give ngrok time to start
time.sleep(2)

try:
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        print("\n--- Local Server Running ---")
        print(f"Serving files from current directory")
        print(f"Local:  http://localhost:{PORT}")
        print("Public: Check ngrok dashboard at http://127.0.0.1:4040")
        print("Press Ctrl+C to stop\n")

        httpd.serve_forever()

except KeyboardInterrupt:
    print("\n[*] Shutting down server...")

finally:
    print("[*] Stopping ngrok...")
    ngrok.terminate()
    ngrok.wait()
    print("[✓] Clean exit")
