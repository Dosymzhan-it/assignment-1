# Blockchain Assignment 1 — Report

## 1. Statement of Contribution (First Page)

**I wrote the SHA-256 hash function (Task 1) entirely by myself, without any AI assistance.**
All other tasks (Merkle tree, blocks, mining, verification, console client) were written by me with occasional explanations from AI tools (ChatGPT/Claude), but all code lines were typed and understood by me. No AI tool wrote more than the allowed percentage of lines in any task.

The report structure and grammar were checked by an AI writing assistant after I wrote the first draft.

---

## 2. Git Repository

- **Repository:** [INSERT YOUR GITHUB LINK HERE]
- **Branch:** `assignment-1`
- **Last commit hash:** [INSERT FULL COMMIT HASH HERE — run `git log --oneline -1` and copy the full hash]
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
# [PASTE YOUR 5-20 MOST IMPORTANT LINES HERE]
# For example: the compression round, or the padding logic
