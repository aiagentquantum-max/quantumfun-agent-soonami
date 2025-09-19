# QuantumFun AI Guardian Agent

An AI-powered security agent for monitoring Ethereum blockchain transactions and detecting suspicious activity.
Integrates with **Morpheus Network (mor.org)** to protect smart contracts and assets.

---

## Features
- Real-time monitoring of pending Ethereum transactions
- AI anomaly detection using Isolation Forest
- REST API endpoints for Morpheus integration
- Containerized with Docker for easy deployment
- Extensible design for post-quantum cryptography checks

---

## Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/quantumfun-agent.git
cd quantumfun-agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the agent
```bash
python app.py
```

Test the health check:
```bash
curl http://127.0.0.1:8000/health
```

---

## Docker Deployment
```bash
docker build -t quantumfun-agent .
docker run -p 8000:8000 quantumfun-agent
```

---

## REST API Endpoints
| Endpoint | Method | Description |
|-----------|--------|-------------|
| `/health` | GET | Check if agent is running |
| `/scan` | GET | Scan Ethereum transactions manually |
| `/alert` | POST | Send suspicious transactions to Morpheus |

---

## Morpheus Integration
1. Create an API key in Morpheus Developer Console.
2. Configure a webhook to point to `/alert`.
3. Build a workflow that freezes suspicious wallets automatically.

---

## Security Notes
- Store API keys in environment variables, **never hardcode them**.
- Train the AI model on historical blockchain data for higher accuracy.
- Consider adding post-quantum cryptography checks to future-proof transactions.