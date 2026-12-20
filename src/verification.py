"""
verification.py — Verify the blockchain with hashes.

Written by: Student (at least 3 lines out of 5 must be own work)
"""

from src.hash_lib import sha256
from src.merkle import merkle_root


def verify_blockchain(blocks):
    """
    Verify the entire blockchain from genesis.

    Checks:
    1. Block numbers are in order
    2. Each block contains hash of previous block
    3. Merkle root matches records
    4. Block hash matches header
    5. Block hash starts with "00" (except genesis)

    Returns:
        (True, "Blockchain is valid") or (False, "Block N: reason")
    """
    for i, block in enumerate(blocks):
        # Check 1: block numbers in order
        if block.number != i:
            return False, f"Block {i}: wrong block number (expected {i}, got {block.number})"

        # Check 2: previous hash link
        if i > 0:
            expected_prev = blocks[i - 1].block_hash()
            if block.previous_hash != expected_prev:
                return False, f"Block {i}: wrong previous hash"

        # Check 3: Merkle root
        recalculated_root = merkle_root(block.records)
        if recalculated_root != block.merkle_root:
            return False, f"Block {i}: wrong Merkle root"

        # Check 4: block hash
        recalculated_hash = block.block_hash()
        saved_hash = block.to_dict().get("hash", recalculated_hash)
        if recalculated_hash != saved_hash:
            return False, f"Block {i}: wrong block hash"

        # Check 5: proof of work (except genesis)
        if i > 0 and not recalculated_hash.startswith("00"):
            return False, f"Block {i}: hash does not start with 00"

    return True, "Blockchain is valid"
