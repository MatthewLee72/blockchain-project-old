# CSEE 4119 Spring 2025, Project
## Matthew Lee, Sungjun Lee, Allison Liu, Matthew Lou


## How to Run

### How to Run `cli.py`

example:

to run tracker: `python3 cli.py tracker --port 8000`

to run a mining node: `python3 cli.py node --tracker-ip 127.0.0.1 --tracker-port 8000 --miner` run in x terminals for x amount of miners

repl has these commands:

```
Commands:
  peers                  List connected peers
  show-chain             Display the blockchain
  post-tx S R A          Post a transaction (sender, receiver, amount)
  txns                   Show all transactions in form SENDER RECEIVER AMOUNT
  mine                   Mine pending transactions into a new block
  balances               Show all wallet balances
  balance ADDR           Show wallet balance for address
  fund ADDR AMOUNT       Seed an address with initial balance
  exit                   Exit CLI and shut down node
```

### How to Run Web Application

================================FILL IN=====================================

## Description of Files

### `block.py`

Contains Block class, representing a block in the chain

### `blockchain.py`

Contains BlockChain class, representing the whole blockcahin. Also contains functions `get_balance()`, `validate_transaction()`, and `update_balance()`.

### `mempool.py`

Contains Mempool class to contain all pending transactions of the node.

### `node.py`

Contains Node class, representing a node in the blockchain. Also contains functions `read_data()`, `send_data()`, `create_tracker_node()`, `create_miner_node()`

### `protocols.py`

Contains class ProtocolType for protocols of different message types.

### `transaction.py`

Contains Transaction class

## Assumptions

****Assume there's always a miner
# blockchain-project-old
