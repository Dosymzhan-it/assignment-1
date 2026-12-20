# Blockchain Assignment 1

Bitcoin-style mining: hash, Merkle tree, and simple Proof of Work.

## ⚠️ Warning

This code is simplified and has **not been audited**. Never use it for real data or real money.

**Files containing machine-generated lines:** `src/merkle.py`, `src/block.py`, `src/mining.py`, `src/verification.py`, `src/client.py`, `tests/` (marked in comments)

**Files written entirely by the student:** `src/hash_lib.py` (Task 1 — must be written by hand)

## Structure

```text
├── src/
│   ├── __init__.py
│   ├── hash_lib.py       # Task 1: SHA-256 from scratch (STUDENT'S OWN WORK)
│   ├── merkle.py         # Task 2: Merkle tree
│   ├── block.py          # Task 3: Block structure + file management
│   ├── mining.py         # Task 4: Proof of Work mining
│   ├── verification.py   # Task 5: Blockchain verification
│   └── client.py         # Task 6: Console client
├── tests/
│   ├── test_hash.py        # Tests for hash function
│   ├── test_merkle.py      # Tests for Merkle tree
│   ├── test_mining.py      # Tests for mining
│   └── test_verification.py # Tests for verification
├── report/
│   └── draft.md          # Report draft (written before corrections)
├── PROMPTS.md            # Log of AI prompts used
└── README.md             # This file
```
## How to Run

1. **Implement SHA-256** in `src/hash_lib.py` (Task 1). This is the only part that must be written entirely by you.

2. **Run tests:**
   ```bash
   python -m pytest tests/ -v 
   ```
   python -m src.client Miner1

   python -m src.client Miner1 mychain.json

   # Window 1
python -m src.client Miner1 chain.json

# Window 2
python -m src.client Miner2 chain.json

