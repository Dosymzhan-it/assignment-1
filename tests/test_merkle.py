"""
Tests for Merkle tree.
Run: python -m pytest tests/test_merkle.py -v
"""

from src.merkle import merkle_root, merkle_proof, verify_proof
from src.hash_lib import sha256


def test_two_records():
    """Merkle root of ['a', 'b'] — known value."""
    root = merkle_root(["a", "b"])
    expected = "62af5c3cb8da3e4f25061e829ebeea5c7513c54949115b1acc225930a90154da"
    assert root == expected


def test_three_records():
    """Merkle root of ['a', 'b', 'c'] — odd count, last repeated."""
    root = merkle_root(["a", "b", "c"])
    expected = "0bdf27bf7ec894ca7cadfe491ec1a3ece840f117989e8c5e9bd7086467bf6c38"
    assert root == expected


def test_single_record():
    """One record: root = hash of that record."""
    root = merkle_root(["only"])
    expected = sha256("only")
    assert root == expected


def test_empty():
    """Empty list returns None."""
    assert merkle_root([]) is None


def test_four_records():
    """Four records: two levels of pairing."""
    records = ["a", "b", "c", "d"]
    root = merkle_root(records)
    assert root is not None
    assert len(root) == 64


def test_proof_two_records():
    """Proof for first of two records."""
    records = ["a", "b"]
    proof, root = merkle_proof(records, 0)
    assert len(proof) == 1
    assert verify_proof("a", proof, root)


def test_proof_three_records():
    """Proof works for odd count."""
    records = ["a", "b", "c"]
    for i in range(3):
        proof, root = merkle_proof(records, i)
        assert verify_proof(records[i], proof, root)


def test_proof_tampered():
    """Tampered record fails proof."""
    records = ["a", "b", "c"]
    proof, root = merkle_proof(records, 0)
    assert not verify_proof("tampered", proof, root)


def test_proof_wrong_index():
    """Invalid index returns None."""
    proof, root = merkle_proof(["a", "b"], 5)
    assert proof is None
