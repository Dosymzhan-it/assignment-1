"""
merkle.py — Merkle tree implementation.
Uses the student's own SHA-256 from sha256.py.

Written by: Student (with up to 40% allowed from AI, marked accordingly)
"""

from src.hash_lib import sha256


def hash_record(record):
    """Hash a single record (transaction text) using our own SHA-256."""
    return sha256(record)


def merkle_root(records):
    """
    Build a Merkle tree from a list of records and return the root hash.

    - Hash every record → leaves
    - Join hashes in pairs (left + right, as hex text) and hash each pair
    - If odd number, repeat the last one (Bitcoin style)
    - Repeat until one hash remains

    Args:
        records: list of strings (transactions)

    Returns:
        str: Merkle root (hex string), or None if records is empty
    """
    if not records:
        return None

    # Step 1: hash each record → leaves
    level = [hash_record(r) for r in records]

    # Step 2: build tree bottom-up
    while len(level) > 1:
        next_level = []
        for i in range(0, len(level), 2):
            left = level[i]
            if i + 1 < len(level):
                right = level[i + 1]
            else:
                right = level[i]  # odd: repeat last
            combined = left + right
            next_level.append(sha256(combined))
        level = next_level

    return level[0]


def merkle_proof(records, index):
    """
    Generate a Merkle proof for the record at the given index.

    Returns a list of (hash, position) tuples where position is
    'left' or 'right', showing which sibling hash to combine with
    at each level.

    Args:
        records: list of strings
        index: int — which record to prove

    Returns:
        list of (hash_hex, 'left'|'right') tuples, root hash
    """
    if not records or index < 0 or index >= len(records):
        return None, None

    level = [hash_record(r) for r in records]
    proof = []
    idx = index

    while len(level) > 1:
        next_level = []
        for i in range(0, len(level), 2):
            left = level[i]
            if i + 1 < len(level):
                right = level[i + 1]
            else:
                right = level[i]

            # If our node is the left child, sibling is on the right
            if idx == i:
                proof.append((right, 'right'))
            elif idx == i + 1:
                proof.append((left, 'left'))

            next_level.append(sha256(left + right))
        level = next_level
        idx = idx // 2

    return proof, level[0]


def verify_proof(record, proof, root):
    """
    Verify a Merkle proof: does this record lead to this root?

    Args:
        record: str — the transaction text
        proof: list of (hash, 'left'|'right') tuples
        root: str — expected Merkle root

    Returns:
        bool
    """
    current = hash_record(record)
    for sibling_hash, position in proof:
        if position == 'left':
            combined = sibling_hash + current
        else:
            combined = current + sibling_hash
        current = sha256(combined)
    return current == root
