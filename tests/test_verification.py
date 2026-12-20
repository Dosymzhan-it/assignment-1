"""
Tests for blockchain verification.
Run: python -m pytest tests/test_verification.py -v
"""

from src.verification import verify_blockchain
from src.mining import mine_block_correct


def test_valid_chain():
    """A freshly mined chain is valid."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    valid, msg = verify_blockchain([b0, b1])
    assert valid


def test_wrong_block_number():
    """Wrong block number is detected."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.number = 99
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
    assert "wrong block number" in msg


def test_wrong_previous_hash():
    """Broken chain link is detected."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.previous_hash = "0" * 64
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
    assert "previous hash" in msg


def test_wrong_merkle_root():
    """Tampered record changes Merkle root."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.records[1] = "tampered"
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
    assert "Merkle root" in msg


def test_wrong_block_hash():
    """Wrong block hash is detected."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.nonce = 999999
    valid, msg = verify_blockchain([b0, b1])
    assert not valid"""
Tests for blockchain verification.
Run: python -m pytest tests/test_verification.py -v
"""

from src.verification import verify_blockchain
from src.mining import mine_block_correct


def test_valid_chain():
    """A freshly mined chain is valid."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    valid, msg = verify_blockchain([b0, b1])
    assert valid


def test_wrong_block_number():
    """Wrong block number is detected."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.number = 99
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
    assert "wrong block number" in msg


def test_wrong_previous_hash():
    """Broken chain link is detected."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.previous_hash = "0" * 64
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
    assert "previous hash" in msg


def test_wrong_merkle_root():
    """Tampered record changes Merkle root."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.records[1] = "tampered"
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
    assert "Merkle root" in msg


def test_wrong_block_hash():
    """Wrong block hash is detected."""
    b0 = mine_block_correct([], ["genesis"], "Miner1")
    b1 = mine_block_correct([b0], ["tx1"], "Miner1")
    b1.nonce = 999999
    valid, msg = verify_blockchain([b0, b1])
    assert not valid
