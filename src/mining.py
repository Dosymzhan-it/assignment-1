"""
mining.py — Proof of Work mining.

Written by: Student (with up to 2 lines out of 5 allowed from AI,
marked with # generated, functions prefixed with gen_)
"""

from src.hash_lib import sha256
from src.merkle import merkle_root
from src.block import Block


def mine_block_correct(blocks, waiting_records, miner_name):
    """
    Mine a new block with simple Proof of Work.

    Steps:
    1. Take all waiting records, put reward record first
    2. Build Merkle tree, get root
    3. Fill header with previous block hash
    4. PoW: increment nonce until block hash starts with "00"
    5. Return the new block

    Args:
        blocks: list of existing Block objects
        waiting_records: list of pending transaction strings
        miner_name: str — name of the miner

    Returns:
        Block — the newly mined block
    """
    import time

    # Step 1: reward record first
    all_records = [f"reward -> {miner_name}: 50"] + list(waiting_records)

    # Step 2: Merkle root
    root = merkle_root(all_records)

    # Step 3: previous hash
    if blocks:
        prev_hash = blocks[-1].block_hash()
        block_number = blocks[-1].number + 1
    else:
        prev_hash = "0" * 64
        block_number = 0

    # Step 4: Proof of Work
    timestamp = time.time()
    nonce = 0
    while True:
        header = (
            f"{block_number}|"
            f"{timestamp}|"
            f"{prev_hash}|"
            f"{root}|"
            f"{miner_name}|"
            f"{nonce}"
        )
        block_hash = sha256(header)
        if block_hash.startswith("00"):
            break
        nonce += 1

    # Build block
    block = Block.__new__(Block)
    block.number = block_number
    block.timestamp = timestamp
    block.previous_hash = prev_hash
    block.merkle_root = root
    block.miner = miner_name
    block.nonce = nonce
    block.records = all_records

    return block
