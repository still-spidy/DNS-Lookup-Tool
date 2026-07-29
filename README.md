# DNS Lookup Tool

A simple Python-based DNS Lookup Tool that performs both **Forward DNS Lookup** (Domain → IP Address) and **Reverse DNS Lookup** (IP Address → Domain Name).

The tool automatically detects whether the user enters a domain name or an IP address and performs the appropriate lookup.

## Features

- Forward DNS Lookup (Domain → IPv4 Address)
- Reverse DNS Lookup (IPv4/IPv6 → Domain Name)
- Automatic detection of domain names and IP addresses
- Supports both IPv4 and IPv6 reverse lookups
- Graceful error handling for invalid domains and IP addresses
- Clean and easy-to-read command-line output

## Technologies Used

- Python 3
- `socket` module
- `ipaddress` module

## Installation

Clone the repository:

```bash
git clone https://github.com/<your-username>/DNS-Lookup-Tool.git
```

Navigate to the project directory:

```bash
cd DNS-Lookup-Tool
```

## Usage

Run the script:

```bash
python dns_lookup.py
```

or

```bash
python3 dns_lookup.py
```

When prompted, enter either:

- A domain name

```text
google.com
```

or

- An IP address

```text
8.8.8.8
```

The tool will automatically determine the input type and perform the appropriate DNS lookup.

## Example Output

### Forward Lookup

```text
Enter target: openai.com

Fetching Details....

========================
DNS Lookup Result
========================
Domain Name : openai.com
IPv4        : 172.64.xxx.xxx
========================
```

### Reverse Lookup

```text
Enter target: 8.8.8.8

Fetching Details....

========================
DNS Lookup Result
========================
IPv4        : 8.8.8.8
Domain Name : dns.google
========================
```

## Project Structure

```
DNS-Lookup-Tool/
│
├── dns_lookup.py
└── README.md
```

## Disclaimer

This project is intended for educational purposes only. Use it only on systems that you own or have permission to test.
