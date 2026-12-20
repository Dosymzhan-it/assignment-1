"""
Tests for mining (Proof of Work).
Run: python -m pytest tests/test_mining.py -v
"""

from src.mining import mine_block_correct
from src.verification import verify_blockchain


def test_mine_first_block():
    """Mining on empty chain creates block 0."""
    block = mine_block_correct([], ["tx1"], "Miner1")
    assert block.number == 0
    assert block.records[0] == "reward -> Miner1: 50"
    assert "tx1" in block.records
    assert block.block_hash().startswith("00")


def test_mine_second_block():
    """Mining after existing block links correctly."""
    b0 = mine_block_correct([], [], "Miner1")
    b1 = mine_block_correct([b0], ["tx1", "tx2"], "Miner2")
    assert b1.number == 1
    assert b1.previous_hash == b0.block_hash()
    assert b1.block_hash().startswith("00")


def test_mine_empty_waiting():
    """Mining with no waiting records still creates reward."""
    b0 = mine_block_correct([], [], "Miner1")
    assert len(b0.records) == 1
    assert b0.records[0] == "reward -> Miner1: 50"


def test_mined_blocks_verify():
    """Mined blocks pass verification."""
    b0 = mine_block_correct([], ["tx1"], "Miner1")
    b1 = mine_block_correct([b0], ["tx2"], "Miner2")
    valid, msg = verify_blockchain([b0, b1])
    assert valid, msg
