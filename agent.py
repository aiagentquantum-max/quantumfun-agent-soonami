import numpy as np
import logging
from web3 import Web3
from sklearn.ensemble import IsolationForest

INFURA_URL = "https://mainnet.infura.io/v3/YOUR_INFURA_API_KEY"
web3 = Web3(Web3.HTTPProvider(INFURA_URL))

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# AI Model
model = IsolationForest(n_estimators=100, contamination=0.01, random_state=42)
baseline_data = np.random.rand(100, 3)  # [value, gasPrice, nonce]
model.fit(baseline_data)

def extract_features(tx):
    return [
        float(web3.from_wei(tx['value'], 'ether')),
        float(tx['gasPrice']),
        float(tx['nonce'])
    ]

def analyze_transaction(tx):
    try:
        features = np.array(extract_features(tx)).reshape(1, -1)
        prediction = model.predict(features)
        return {
            "hash": tx['hash'].hex(),
            "from": tx['from'],
            "to": tx.get('to'),
            "value": float(web3.from_wei(tx['value'], 'ether')),
            "risk": int(prediction[0])  # -1 = suspicious, 1 = normal
        }
    except Exception as e:
        logging.error(f"Error analyzing transaction: {e}")
        return None

def scan_pending_transactions(limit=10):
    block = web3.eth.get_block('pending', full_transactions=True)
    suspicious = []
    for tx in block.transactions[:limit]:
        result = analyze_transaction(tx)
        if result and result["risk"] == -1:
            suspicious.append(result)
    return suspicious