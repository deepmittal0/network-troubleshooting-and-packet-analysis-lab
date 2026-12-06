# Network Troubleshooting — Packet Loss Analysis

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Computes packet-loss rates from authorized synthetic sent/received counts.

## Quick start
Python 3.11+; standard library only.

```bash
python packet_metrics.py 100 85
python -m unittest discover -s tests
```

## Limitations
Does not parse PCAP files or capture live network traffic; retransmission and DNS analysis remain future work.

All bundled examples are synthetic.
