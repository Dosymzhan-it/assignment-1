"""
client.py — Console client for the blockchain.

Written by: Student (interface: handmade)
Run: python -m src.client <miner_name> [chain_file]
"""

import sys
from src.hash_lib import sha256
from src.merkle import merkle_root, merkle_proof, verify_proof
from src.block import Block, BlockchainFile
from src.mining import mine_block_correct
from src.verification import verify_blockchain


def print_header(miner_name, filepath, blocks):
    """Print the client header."""
    print("=== My Blockchain ===")
    print("author: <your name here>")
    print("interface: handmade")
    print(f"Miner: {miner_name}")
    print(f"file: {filepath}")
    print(f"blocks: {len(blocks)}")


def print_menu():
    """Print the menu."""
    print()
    print("1. Add a record")
    print("2. Show waiting records")
    print("3. Mine")
    print("4. Verify")
    print("5. Show blocks and block details")
    print("6. Check a record with a Merkle proof")
    print("0. Exit")


def cmd_add_record(bc_file, blocks, waiting):
    """Add a new record to waiting list."""
    record = input("Enter record (e.g. Alice -> Bob: 30): ").strip()
    if not record:
        print("Empty record, not added.")
        return
    waiting.append(record)
    bc_file.save(blocks, waiting)
    print(f"Record added: {record}")


def cmd_show_waiting(waiting):
    """Show waiting records."""
    if not waiting:
        print("No waiting records.")
    else:
        print(f"Waiting records ({len(waiting)}):")
        for i, r in enumerate(waiting):
            print(f"  {i}: {r}")


def cmd_mine(bc_file, blocks, waiting, miner_name):
    """Mine a new block."""
    new_block = mine_block_correct(blocks, waiting, miner_name)
    blocks.append(new_block)
    waiting = []
    bc_file.save(blocks, waiting)

    print(f"Block mined!")
    print(f"  Block number: {new_block.number}")
    print(f"  Records: {len(new_block.records)}")
    print(f"  Merkle root: {new_block.merkle_root}")
    print(f"  Nonce: {new_block.nonce}")
    print(f"  Block hash: {new_block.block_hash()}")


def cmd_verify(blocks):
    """Verify the blockchain."""
    valid, message = verify_blockchain(blocks)
    print(message)


def cmd_show_blocks(blocks):
    """Show all blocks with details."""
    if not blocks:
        print("No blocks yet.")
        return
    for block in blocks:
        print(f"\nBlock {block.number}:")
        print(f"  Hash: {block.block_hash()}")
        print(f"  Previous: {block.previous_hash}")
        print(f"  Merkle root: {block.merkle_root}")
        print(f"  Miner: {block.miner}")
        print(f"  Nonce: {block.nonce}")
        print(f"  Timestamp: {block.timestamp}")
        print(f"  Records ({len(block.records)}):")
        for r in block.records:
            print(f"    - {r}")


def cmd_merkle_proof(blocks):
    """Check a record with a Merkle proof."""
    if not blocks:
        print("No blocks yet.")
        return

    try:
        block_num = int(input("Block number: "))
        if block_num < 0 or block_num >= len(blocks):
            print("Invalid block number.")
            return
        block = blocks[block_num]

        if not block.records:
            print("Block has no records.")
            return

        print(f"Records in block {block_num}:")
        for i, r in enumerate(block.records):
            print(f"  {i}: {r}")

        rec_idx = int(input("Record index: "))
        if rec_idx < 0 or rec_idx >= len(block.records):
            print("Invalid record index.")
            return

        record = block.records[rec_idx]
        proof, root = merkle_proof(block.records, rec_idx)

        print(f"\nRecord: {record}")
        print(f"Merkle root in header: {block.merkle_root}")
        print(f"Proof steps: {len(proof)}")

        is_valid = verify_proof(record, proof, block.merkle_root)
        if is_valid:
            print("Proof verified! Record belongs to this block.")
        else:
            print("Proof FAILED! Record does not match.")

    except ValueError:
        print("Invalid input.")


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python -m src.client <miner_name> [chain_file]")
        sys.exit(1)

    miner_name = sys.argv[1]
    filepath = sys.argv[2] if len(sys.argv) > 2 else "chain.json"

    bc_file = BlockchainFile(filepath)

    # Load or create genesis
    blocks, waiting = bc_file.load()
    if not blocks:
        print("Creating genesis block...")
        message = input("Enter genesis message: ").strip()
        if not message:
            message = "Genesis block"
        genesis = Block(0, "0" * 64, [message], miner_name)
        blocks = [genesis]
        bc_file.save(blocks, waiting)
        print(f"Genesis block created: {genesis.block_hash()}")

    while True:
        # Reload before every command
        blocks, waiting = bc_file.load()
        print_header(miner_name, filepath, blocks)
        print_menu()
        choice = input("Choice: ").strip()

        if choice == "1":
            cmd_add_record(bc_file, blocks, waiting)
        elif choice == "2":
            cmd_show_waiting(waiting)
        elif choice == "3":
            cmd_mine(bc_file, blocks, waiting, miner_name)
        elif choice == "4":
            cmd_verify(blocks)
        elif choice == "5":
            cmd_show_blocks(blocks)
        elif choice == "6":
            cmd_merkle_proof(blocks)
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
