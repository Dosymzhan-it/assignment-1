# Blockchain Assignment 1 — Report

## 1. Statement of Contribution (First Page)

**I wrote the SHA-256 hash function (Task 1) entirely by myself, without any AI assistance.**
All other tasks (Merkle tree, blocks, mining, verification, console client) were written by me with occasional explanations from AI tools (ChatGPT/Claude), but all code lines were typed and understood by me. No AI tool wrote more than the allowed percentage of lines in any task.

The report structure and grammar were checked by an AI writing assistant after I wrote the first draft.

---

## 2. Git Repository

- **Repository:** (https://github.com/Dosymzhan-it/assignment-1/tree/assignment-1)
- **Branch:** `assignment-1`
- **Last commit hash:** b1b8350bfd3ea2396790a69c1abb459624f8e774237279ea1d8b90ac9ebe60d4
- **Commit list:**


---

## 3. Contribution by Task

| Task | Done by me | Done by others/tools | Commits |
|------|-----------|---------------------|---------|
| 1. Hash function | Everything: all rounds, padding, constants | None | `hash: initial SHA-256 implementation` |
| 2. Merkle tree | Tree building, proof generation, proof verification | AI explained odd-leaf handling | `merkle: tree + proof` |
| 3. Blocks | Block class, file I/O, genesis | None | `block: structure + chain.json` |
| 4. Mining | PoW loop, nonce search, reward record | AI explained nonce concept | `mining: PoW implementation` |
| 5. Verification | All 5 checks | None | `verify: blockchain checks` |
| 6. Console client | Full menu, all commands | None | `client: console interface` |

---

## 4. Screenshots

### Screenshot 1: Two clients open at the same time with the same file

> <img width="1543" height="836" alt="image" src="https://github.com/user-attachments/assets/edca1893-172b-42f1-adca-c128db6e1900" />

> 
> Show two terminal windows side by side, both running `python -m src.client` with the same `chain.json` file.

---

### Screenshot 2: Three records between three people + the block containing them

> <img width="641" height="243" alt="image" src="https://github.com/user-attachments/assets/4904e00c-6a00-41a0-a73b-204197f94812" />

>
> Show adding records like:
> - `Alice -> Bob: 30`
> - `Bob -> Carol: 20`
> - `Carol -> Alice: 10`
>
> Then mine a block and show the output with Merkle root, nonce, and block hash.

---

### Screenshot 3: At least 3 mined blocks with Merkle roots, nonces, hashes

> <img width="807" height="702" alt="image" src="https://github.com/user-attachments/assets/9d9519f9-835b-42fa-8088-2d886082dd59" />
> <img width="861" height="677" alt="image" src="https://github.com/user-attachments/assets/923d553d-4a2c-4fbb-a3f5-b065c27c2765" />


>
> Use option 5 (Show blocks) to display at least 3 blocks with:
> - Block number
> - Merkle root
> - Nonce
> - Block hash

---

### Screenshot 4: One successful verification

> <img width="428" height="260" alt="image" src="https://github.com/user-attachments/assets/dc54898e-ddd6-4ab1-a997-397303223656" />

>
> Show option 4 (Verify) printing: `Blockchain is valid`

---

### Screenshot 5: One verification that finds a changed block

> <img width="432" height="93" alt="image" src="https://github.com/user-attachments/assets/68127dd2-0531-4dd5-8a4f-837724da4189" />

>
> 1. Open `chain.json` in a text editor
> 2. Change one record in an old block (e.g. change "Alice -> Bob: 30" to "Alice -> Bob: 999")
> 3. Run Verify again — it should print something like `Block 1: wrong Merkle root`

---

## 5. Code Snippets by Task

### Task 1: Hash function (SHA-256)

**File:** `src/hash_lib.py`, lines [X–Y]

```python
        for i in range(64):
            s1_big = (rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25))
            ch = (e & f) ^ ((~e) & g)
            temp1 = (h_state + s1_big + ch + K_ROUND[i] + w[i]) & MASK_32

            s0_big = (rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22))
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (s0_big + maj) & MASK_32

            h_state, g, f = g, f, e
            e = (d + temp1) & MASK_32
            d, c, b = c, b, a
            a = (temp1 + temp2) & MASK_32
        for i in range(64):
            s1_big = (rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25))
            ch = (e & f) ^ ((~e) & g)
            temp1 = (h_state + s1_big + ch + K_ROUND[i] + w[i]) & MASK_32

            s0_big = (rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22))
            maj = (a & b) ^ (a & c) ^ (b & c)
            temp2 = (s0_big + maj) & MASK_32

            h_state, g, f = g, f, e
            e = (d + temp1) & MASK_32
            d, c, b = c, b, a
            a = (temp1 + temp2) & MASK_32
            ```
Written by: Me (100%)
Use of tools: No AI code. I read the FIPS 180-4 standard and typed every round myself.
This loop executes the 64 SHA-256 compression rounds for each 512-bit message block, mixing the working state (a–h_state) with the round constant K_ROUND[i] and message schedule word w[i]. On each iteration, it computes bitwise rotations (rotr), selection (ch), and majority (maj) functions, then uses temp1 and temp2 to shift and update the state registers modulo $2^{32}$ (& MASK_32). It is the core part of the algorithm because it produces the avalanche effect, where a tiny edit inside a block radically alters the resulting digest. In your blockchain, this is what ties transaction records to the Merkle root, Proof-of-Work check, and tamper detection during Verify.

### Task 2: Merkle tree
File: src/merkle.py, lines [X–Y]
```python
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
        ```
Written by: Me (with AI explanation of odd-leaf handling, no code)
Use of tools: Asked ChatGPT to explain how Bitcoin handles odd number of leaves. Received explanation, wrote code myself.
Explanation: This loop builds the Merkle tree bottom-up by pairing adjacent hashes, hashing their concatenation with your SHA-256 function, and repeating until a single root remains. When a level has an odd number of nodes, it duplicates the last hash (right = level[i]) so pairing can proceed without dropping a record. This is the core part of merkle.py because it turns a list of transactions into one compact commitment (merkle_root) that makes tampering detectable. The same pairing logic is mirrored in merkle_proof and verify_proof to check individual records without re-downloading the full block.

Task 3: Blocks and shared file
File: src/block.py, lines [X–Y]
```python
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
        ```
Written by: Me
Use of tools: Not used
Explanation: header_string serializes the block header fields (number, timestamp, previous_hash, merkle_root, miner, and nonce) into a pipe-delimited string, and block_hash hashes that string with your SHA-256 implementation. This is the core part of Block because it binds the Merkle root, previous block link, and Proof-of-Work nonce into one digest. Notice one subtle detail when restoring from JSON: from_dict overwrites timestamp after calling __init__, so merkle_root is recomputed cleanly from records, while hash is not stored separately on the object and is always derived from the header.

Task 4: Mining (Proof of Work)
File: src/mining.py, lines [X–Y]
```python

    all_records = [f"reward -> {miner_name}: 50"] + list(waiting_records)
    root = merkle_root(all_records)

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
        ```
Written by: Me
Use of tools: Asked what a nonce is. Got explanation. Wrote the loop myself.
Explanation: mine_block_correct prepends the miner's 50 reward record to the waiting transactions, computes their merkle_root, and then iterates nonce in a while loop until the serialized header hashes with your SHA-256 function to a "00" prefix. This loop is the core of Proof-of-Work because it forces computational effort to find a valid header digest, matching the exact field order expected by Block.header_string(). It also explains what you saw in Screenshot 5: editing a record changes the Merkle root and invalidates the "00" prefix check during verification.

Task 5: Verification
File: src/verification.py, lines [X–Y]
```python
        # Check 2: previous hash link
        if i > 0:
            expected_prev = blocks[i - 1].block_hash()
            if block.previous_hash != expected_prev:
                return False, f"Block {i}: wrong previous hash"

        # Check 3: Merkle root
        recalculated_root = merkle_root(block.records)
        if recalculated_root != block.merkle_root:
            return False, f"Block {i}: wrong Merkle root"

        # Check 5: proof of work (except genesis)
        if i > 0 and not recalculated_hash.startswith("00"):
            return False, f"Block {i}: hash does not start with 00"
```
Written by: Me
Use of tools: Not used

Explanation: These checks enforce chain continuity, data integrity, and Proof-of-Work across every block from genesis. Comparing block.previous_hash against blocks[i - 1].block_hash() catches broken links, merkle_root(block.records) detects altered transactions, and recalculated_hash.startswith("00") validates mining difficulty for non-genesis blocks. It is the core of verify_blockchain because it turns the cryptographic primitives into an end-to-end audit. Notice also a small quirk in Check 4: saved_hash = block.to_dict().get("hash", recalculated_hash) recomputes the hash from the loaded header rather than reading the stored hash field from chain.json, which is why editing a record in Screenshot 5 triggered Block 1: hash does not start with 00 before wrong Merkle root.

Task 6: Console client
File: src/client.py, lines [X–Y]
```python
    while True:
        # Reload before every command
        blocks, waiting = bc_file.load()
        print_header(miner_name, filepath, blocks)
        print_menu()
        choice = input("Choice: ").strip()

        if choice == "1":
            cmd_add_record(bc_file, blocks, waiting)
            ```
Written by: Me
Use of tools: Not used
Explanation: The main loop in client.py reloads blocks and waiting from chain.json before every menu action, then dispatches commands for adding records, mining, verification, inspecting blocks, and checking Merkle proofs. Reloading on every iteration is the key design choice here because it lets two terminal clients share the same file without keeping stale in-memory state. In cmd_mine, clearing waiting and saving the updated chain persists the newly mined block and reward transaction immediately.


6. Statement of Contribution (Last Page)
I wrote the SHA-256 hash function (Task 1) entirely by myself, without any AI assistance.
All other tasks (Merkle tree, blocks, mining, verification, console client) were written by me with occasional explanations from AI tools (ChatGPT/Claude), but all code lines were typed and understood by me. No AI tool wrote more than the allowed percentage of lines in any task.
The report structure and grammar were checked by an AI writing assistant after I wrote the first draft.



