# Networking Tools (Python)

This repository contains simple networking-related tools developed in Python to better understand core networking concepts such as client-server communication, IP handling, and port scanning.

---

## Projects Included

### 1. Simple HTTP Server

A basic HTTP server built using Python.

**Features:**

* Handles HTTP requests locally
* Runs on a specified port (e.g. 8000)
* Demonstrates client-server communication

**How to run:**

```bash
python server.py
```

Then open your browser and go to:
http://localhost:8000

---

### 2. Network Scanner Tool

A simple networking tool that retrieves the user's local IP address and scans for open ports on a target machine.

**Features:**

* Detects the local machine IP address
* Scans selected ports
* Identifies open and closed ports
* Uses TCP socket connections

**How to run:**

```bash
python scanner_tool.py
```

---

## Example Use Case

Run the HTTP server on port 8000 and then execute the scanner tool to:

* View your local IP address
* Detect that port 8000 is open when the server is running

---

## What I Learned

* How TCP connections work
* Difference between open and closed ports
* Basic client-server communication
* How to retrieve and use IP addresses in Python
* Working with sockets and networking tools

---

## Technologies Used

* Python
* Sockets
* HTTP protocol
