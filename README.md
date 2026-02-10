# Net Discover 🔍

> **Disclaimer:** This tool is intended for **educational purposes and authorized network testing only**. Do not use it on networks you do not own or have explicit permission to test.

A lightweight network discovery tool written in Python.

---

## ✨ Features

* ICMP ping sweep to detect live hosts
* TCP-based host discovery (useful when ICMP is blocked)
* Multi-threaded scanning for improved speed
* Clean and simple CLI interface
* Built-in logging support

---

## 💡 Why This Tool?

Many networks block ICMP echo requests, which makes traditional ping sweeps ineffective. **Net Discover** uses TCP probing as an alternative method to identify active hosts before performing deeper scans.

---

## 🚀 Usage

```bash
# ICMP-based discovery
python net_discover.py --network 192.168.1.0/24 --icmp

# TCP-based discovery
python net_discover.py --network 192.168.1.0/24 --tcp

# ICMP + TCP with custom thread count
python net_discover.py --network 192.168.1.0/24 --icmp --tcp --threads 100
```

---

## ⚙️ Options

* `--network` : Target network in CIDR notation (required)
* `--icmp`    : Enable ICMP ping sweep
* `--tcp`     : Enable TCP-based discovery
* `--threads` : Number of concurrent threads (default depends on implementation)

---

## 📄 Logging

Scan results and errors can be logged to a file for later review (see configuration in the script).

---

## 📌 Notes

* Run with appropriate privileges if required by your OS
* Tested on local networks
* Ideal as a pre-scan step before port scanning or enumeration

---

## 🧠 Author

**Youssef Elsayed**
