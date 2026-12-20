"""
block.py — Block structure and blockchain file management.

Written by: Student (with up to 40% allowed from AI, marked accordingly)
"""

import json
import time
from src.hash_lib import sha256
from src.merkle import merkle_root


class Block:
    """
    A single block in the blockchain.

    Header: number, timestamp, previous_hash, merkle_root, miner, nonce
    Body: list of records (transactions)
    Block hash = hash of the header
    """

    def __init__(self, number, previous_hash, records, miner, nonce=0):
        self.number = number
        self.timestamp = time.time()
        self.previous_hash = previous_hash
        self.merkle_root = merkle_root(records)
        self.miner = miner
        self.nonce = nonce
        self.records = records

    def header_string(self):
        """String representation of the header for hashing."""
        return (
            f"{self.number}|"
            f"{self.timestamp}|"
            f"{self.previous_hash}|"
            f"{self.merkle_root}|"
            f"{self.miner}|"
            f"{self.nonce}"
        )

    def block_hash(self):
        """Hash of the block header."""
        return sha256(self.header_string())

    def to_dict(self):
        """Convert block to dictionary for JSON serialization."""
        return {
            "number": self.number,
            "timestamp": self.timestamp,
            "previous_hash": self.previous_hash,
            "merkle_root": self.merkle_root,
            "miner": self.miner,
            "nonce": self.nonce,
            "records": self.records,
            "hash": self.block_hash(),
        }

    @staticmethod
    def from_dict(data):
        """Reconstruct a Block from a dictionary."""
        block = Block(
            number=data["number"],
            previous_hash=data["previous_hash"],
            records=data["records"],
            miner=data["miner"],
            nonce=data["nonce"],
        )
        block.timestamp = data["timestamp"]
        return block


class BlockchainFile:
    """
    Manages the shared blockchain file (chain.json).
    Reads before every command, writes after every change.
    """

    def __init__(self, filepath="chain.json"):
        self.filepath = filepath

    def load(self):
        """
        Load blockchain and waiting records from file.
        Returns (blocks, waiting_records).
        If file doesn't exist, returns empty lists.
        """
        try:
            with open(self.filepath, "r") as f:
                data = json.load(f)
            blocks = [Block.from_dict(b) for b in data.get("blocks", [])]
            waiting = data.get("waiting", [])
            return blocks, waiting
        except FileNotFoundError:
            return [], []

    def save(self, blocks, waiting):
        """Save blockchain and waiting records to file."""
        data = {
            "blocks": [b.to_dict() for b in blocks],
            "waiting": waiting,
        }
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)

    def create_genesis(self, miner_name, message):
        """
        Create the genesis block with a single message record.
        Only called when the file doesn't exist yet.
        """
        genesis = Block(
            number=0,
            previous_hash="0" * 64,
            records=[message],
            miner=miner_name,
        )
        blocks = [genesis]
        self.save(blocks, [])
        return genesis
