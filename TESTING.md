# CSEE 4119 Spring 2025, Project Testing File
## Matthew Lee, Sungjun Lee, Allison Liu, Matthew Lou

## mining blocks decode/encode

testing only the mining function:

```
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
> mine 
Mining new block #1 with 0 transactions...
Mined and broadcast block #1
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=0000007e1255902106f784f735ba4ad80a7f6267d5b2d762886013f40e2f075e prev=0000000000000000000000000000000000000000000000000000000000000000
```

difficulty: 10, mined 138 blocks in 15 sec
```
...
#136 hash=0013e09ed96c64a198b1216a8dd53a8d9d8c7e247bb2d4304702d1aa31ae0a44 prev=002a89d5e96928b874887f9bffe1ab533e723e900f6e54c4da07e1a76e1763f7
#137 hash=00234c52dcf97a56548ecfa8e64dbb91c1ff34d26e68d5c3e573e14fc8137eee prev=0013e09ed96c64a198b1216a8dd53a8d9d8c7e247bb2d4304702d1aa31ae0a44
#138 hash=000e3bb8e926ab8b845698b80d77a3c6069972e16f64508298bc6a98fa164a38 prev=00234c52dcf97a56548ecfa8e64dbb91c1ff34d26e68d5c3e573e14fc8137eee
```

difficulty: 25, mined 2 blocks in 2.5 mins

```
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=000000400528cce157c17997bbfe09313de767e50ebe2b56dc240ef43a6c38b3 prev=0000000000000000000000000000000000000000000000000000000000000000
```

## block insertion into chain

below is output of a mining node inserting block into the chain
```
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
> balances
No wallets have balances yet.
> inserting next block 1
updating balances for transaction d8e05b6e-0e09-41b0-a4a3-6f2a7158f2aa
inserting next block 2
updating balances for transaction fbb280f3-c550-4030-8afe-96d23130a606
> balances
55878: 20.0
> txns
CHAIN_ADMIN 55878 10
CHAIN_ADMIN 55878 10
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=000010aa9a8cbf5fce841e55288b974d8213492d64b49a9253e2d65bdab2a1aa prev=0000000000000000000000000000000000000000000000000000000000000000
#2 hash=000003a844e2d9731249c5658ba84ddce9cf2f3ea08f21990c507881ec450baf prev=000010aa9a8cbf5fce841e55288b974d8213492d64b49a9253e2d65bdab2a1aa
```

## node join/leave

node A chain before node B joins:

```
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=000016c12a40d76e9f7a687e4579c5455326d6a69037034a4c631503e69503f1 prev=0000000000000000000000000000000000000000000000000000000000000000
#2 hash=000008737f68d53327d96bf7078e39c10c6a842958699878e17a0bdd8fdf5c88 prev=000016c12a40d76e9f7a687e4579c5455326d6a69037034a4c631503e69503f1
> peers
('127.0.0.1', 8000)
```

node A sees node B join
```
Received incoming connection from ('127.0.0.1', 55907)

> peers
('127.0.0.1', 8000)
('127.0.0.1', 55907)
```

node B join and catches up on chain

```
Attempting to connect to external sock: 8000
Entering REPL. Type 'help' for commands.
> Attempting to connect to external sock: 55896
inserting next block 1
updating balances for transaction c082cac9-9da9-474d-b8b4-f72dcd5f88da
inserting next block 2
updating balances for transaction 6d1f4af8-531b-4349-b491-4448aebb3a27
Still invalid @4, going back further
Still invalid @3, going back further
Still invalid @2, going back further
{'55905': 20.0}
{'55905': 10.0}
inserting next block 1
updating balances for transaction 6f6714f5-23a2-480c-901e-69ea0dea03f2
inserting next block 2
updating balances for transaction fa1f92de-f420-4a27-9dc1-8d04c0d3cd2a
inserting next block 3
updating balances for transaction c7a119d8-9d05-4cb2-865b-814c4b1f35b9
inserting next block 4
updating balances for transaction d5230a4b-988c-465f-b9ce-d730d32e569b
#########FORK RESOLVED!!#########
{'55905': 0.0, '55896': 40.0}
{'55905': 0.0, '55896': 30.0}
{'55905': 0.0, '55896': 20.0}
inserting next block 2
updating balances for transaction fa1f92de-f420-4a27-9dc1-8d04c0d3cd2a
inserting next block 3
updating balances for transaction c7a119d8-9d05-4cb2-865b-814c4b1f35b9
inserting next block 4
updating balances for transaction d5230a4b-988c-465f-b9ce-d730d32e569b
#########FORK RESOLVED!!#########
inserting next block 5
updating balances for transaction 0394413d-c114-4550-8539-63127a21cec0

> show-chaininserting next block 6
updating balances for transaction b11fd0a0-e62e-418e-a017-494f7abc23b6

#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=000016c12a40d76e9f7a687e4579c5455326d6a69037034a4c631503e69503f1 prev=0000000000000000000000000000000000000000000000000000000000000000
#2 hash=000008737f68d53327d96bf7078e39c10c6a842958699878e17a0bdd8fdf5c88 prev=000016c12a40d76e9f7a687e4579c5455326d6a69037034a4c631503e69503f1
#3 hash=00001c269175380d0cc5e3dda8d989fea6147920bc692834cd37a4d4e8ef607b prev=000008737f68d53327d96bf7078e39c10c6a842958699878e17a0bdd8fdf5c88
#4 hash=00000165ec7038c78ea186601c14883996d303274f2868322901490fa5a6cede prev=00001c269175380d0cc5e3dda8d989fea6147920bc692834cd37a4d4e8ef607b
#5 hash=0000167eb0d37657dcd409b494af76a9825c535383e6ae34f1ec8dc7e30dbfa4 prev=00000165ec7038c78ea186601c14883996d303274f2868322901490fa5a6cede
#6 hash=00000f7de07521523f3375329a4e5fe51f3fbd217895dd70a72b5f10a1db5841 prev=0000167eb0d37657dcd409b494af76a9825c535383e6ae34f1ec8dc7e30dbfa4

> peers
('127.0.0.1', 8000)
('127.0.0.1', 55896)
```

node A leaves, tracker and node B sees

```
Removing node ('127.0.0.1', 55897) from network
```

node B peers (just the tracker)
```
> peers
('127.0.0.1', 8000)
```

## forking without gossiping

node A has the below chain

```
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=00005746fb0d585712e2f4d2a54cbf4c6648d3489440eccf3038edb5d60b9e25 prev=0000000000000000000000000000000000000000000000000000000000000000
#2 hash=0000074cd9e69e8bc452fb64232683f0190981f49d57b3559f8c9051412718b7 prev=00005746fb0d585712e2f4d2a54cbf4c6648d3489440eccf3038edb5d60b9e25
```

node B has the below chain

```
> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=00005746fb0d585712e2f4d2a54cbf4c6648d3489440eccf3038edb5d60b9e25 prev=0000000000000000000000000000000000000000000000000000000000000000
#2 hash=00005bacfaa890c78531189b5ede9325f49eba75523165ccb7fc735fb81af993 prev=00005746fb0d585712e2f4d2a54cbf4c6648d3489440eccf3038edb5d60b9e25
#3 hash=0000009be2b23d332282897ba09106b92e12b85ec596cb221b3eab23269cf03a prev=00005bacfaa890c78531189b5ede9325f49eba75523165ccb7fc735fb81af993
```

node A detects fork and works to resolve
```
> Current block: 1
merging right
Union: 1 -> 3
{'56089': 20.0}
#########FORK RESOLVED!!######### ID: 3
1 -> 3

> show-chain
#0 hash=0000000000000000000000000000000000000000000000000000000000000000 prev=0000000000000000000000000000000000000000000000000000000000000000
#1 hash=00005746fb0d585712e2f4d2a54cbf4c6648d3489440eccf3038edb5d60b9e25 prev=0000000000000000000000000000000000000000000000000000000000000000
#2 hash=00005bacfaa890c78531189b5ede9325f49eba75523165ccb7fc735fb81af993 prev=00005746fb0d585712e2f4d2a54cbf4c6648d3489440eccf3038edb5d60b9e25
#3 hash=0000009be2b23d332282897ba09106b92e12b85ec596cb221b3eab23269cf03a prev=00005bacfaa890c78531189b5ede9325f49eba75523165ccb7fc735fb81af993
```


## gossiping and forking with gossiping

despite some nodes only talking to specific neighbors, all chains are synced

node A

```
> peers
('127.0.0.1', 8000)
('127.0.0.1', 56661)
('127.0.0.1', 56698)
('127.0.0.1', 56702)
('127.0.0.1', 56719)
('127.0.0.1', 56724)
```

node B
```
> peers
('127.0.0.1', 8000)
('127.0.0.1', 56697)
('127.0.0.1', 56695)
('127.0.0.1', 56703)
('127.0.0.1', 56720)
('127.0.0.1', 56725)
```

node C
```
> peers
('127.0.0.1', 8000)
('127.0.0.1', 56695)
('127.0.0.1', 56661)
('127.0.0.1', 56718)
('127.0.0.1', 56723)
```

node D

```
> peers
('127.0.0.1', 8000)
('127.0.0.1', 56700)
('127.0.0.1', 56695)
('127.0.0.1', 56661)
```

node E

```
peers
('127.0.0.1', 8000)
('127.0.0.1', 56700)
('127.0.0.1', 56695)
('127.0.0.1', 56661)
```

**requesting new neighbor**

shut down full nodes
```
> exit
Shutting down node...
```

light node sees full nodes left, all neighbor nodes of light node dropped, requested new neighbors
```
> network has 4 nodes
Removing node ('127.0.0.1', 57238) from network
network has 3 nodes
Removing node ('127.0.0.1', 57226) from network
network has 2 nodes
Removing node ('127.0.0.1', 57189) from network
network has 1 nodes
requesting a neighbor
Removing node ('127.0.0.1', 57186) from network
```



**forks**

node D
```
Current block: 405
#405: Requesting block #404, going back further
Current block: 404
merging right
Union: 404 -> 405
#404: Requesting block #403, going back further
Current block: 403
merging right
Union: 403 -> 405
#403: Requesting block #402, going back further
Current block: 402
merging right
Union: 402 -> 405
{'56695': 1290.0, '56700': 1340.0, '56704': 10.0, '56716': 1400.0}
{'56695': 1290.0, '56700': 1340.0, '56704': 10.0, '56716': 1390.0}
#########FORK RESOLVED!!######### ID: 405
402 -> 405
```

node B
```
> Current block: 404
#404: Requesting block #403, going back further
Current block: 403
merging right
Union: 403 -> 404
#403: Requesting block #402, going back further
Current block: 402
merging right
Union: 402 -> 404
{'56658': 0.0, '56695': 1290.0, '56700': 1340.0, '56704': 10.0, '56716': 1390.0}
#########FORK RESOLVED!!######### ID: 404
402 -> 404
```

node G
```
> Current block: 404
#404: Requesting block #403, going back further
Current block: 403
merging right
Union: 403 -> 404
#403: Requesting block #402, going back further
Current block: 402
merging right
Union: 402 -> 404
{'56695': 1290.0, '56700': 1340.0, '56704': 10.0, '56716': 1390.0}
#########FORK RESOLVED!!######### ID: 404
402 -> 404
```

node C (longest chain, no need to update)

## transaction posting

full node:

```
> balances   
56494: 40.0
> post-tx 56494 bob 20
Transaction broadcast: c51f964f-9974-4ef1-95e8-a74a10b1856c 56494->bob 20.0
> txns
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
56494 bob 20.0
> balances
56494: 70.0
bob: 20.0
```

light node (txn gets broadcast to full node who mines block with the txn)

```
> balances
56494: 270.0
bob: 20.0
> post-tx bob alice 10
Transaction broadcast: 546ae425-bd93-425c-9d76-4e67e157dd35 bob->alice 10.0
> txns
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
56494 bob 20.0
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
CHAIN_ADMIN 56494 10
bob alice 10.0
CHAIN_ADMIN 56494 10
> balances
56494: 300.0
bob: 10.0
alice: 10.0
```

## insufficient balance

```
> balance alice
Balance of alice: 0.0
> post-tx alice bob 10
Transaction broadcast: aa9d5693-4b96-4438-b11f-29c34f275755 alice->bob 10.0
> insufficient balance
```

## transaction reversion on fork resolution

```
Current block: 214
#214: Requesting block #213, going back further
{'57393': 667.0, '57396': 680.0, '57401': 750.0, 'alice': 33.0}
Current block: 213
merging right
Union: 213 -> 214
#213: Requesting block #212, going back further
{'57393': 667.0, '57396': 680.0, '57401': 750.0, 'alice': 33.0}
Current block: 212
merging right
Union: 212 -> 214
{'57393': 667.0, '57396': 680.0, '57401': 750.0, 'alice': 33.0}
#########FORK RESOLVED!!######### ID: 214
212 -> 214
{'57393': 677.0, '57396': 670.0, '57401': 770.0, 'alice': 33.0}
```

can also see from the mempools. before resolving the fork, we see 2 transactions in the mempool. after resolving the fork, we see two new transactions. one of the transactions is a new incoming transaction while another one was an old transaction that got reversed.

```
MEMPOOL: {Transaction(sender='CHAIN_ADMIN', receiver='58296', amount=10, id='a60dabe6-486a-4f13-90e1-7c60f5e12bdb', timestamp=1746497890.581415), Transaction(sender='CHAIN_ADMIN', receiver='58290', amount=10, id='08d22840-0da4-4e06-858b-17c9601ddada', timestamp=1746497887.704897)}
Current block: 31
#31: Requesting block #30, going back further
MEMPOOL: {Transaction(sender='CHAIN_ADMIN', receiver='58296', amount=10, id='a60dabe6-486a-4f13-90e1-7c60f5e12bdb', timestamp=1746497890.581415), Transaction(sender='CHAIN_ADMIN', receiver='58290', amount=10, id='08d22840-0da4-4e06-858b-17c9601ddada', timestamp=1746497887.704897)}
Current block: 30
merging right
Union: 30 -> 31
#30: Requesting block #29, going back further
MEMPOOL: {Transaction(sender='CHAIN_ADMIN', receiver='58296', amount=10, id='a60dabe6-486a-4f13-90e1-7c60f5e12bdb', timestamp=1746497890.581415), Transaction(sender='CHAIN_ADMIN', receiver='58290', amount=10, id='08d22840-0da4-4e06-858b-17c9601ddada', timestamp=1746497887.704897)}
Current block: 29
merging right
Union: 29 -> 31
{'58290': 150.0, '58296': 70.0, '58292': 80.0}
#########FORK RESOLVED!!######### ID: 31
29 -> 31
MEMPOOL: {Transaction(sender='CHAIN_ADMIN', receiver='58296', amount=10, id='a60dabe6-486a-4f13-90e1-7c60f5e12bdb', timestamp=1746497890.581415), Transaction(sender='CHAIN_ADMIN', receiver='58290', amount=10, id='08d22840-0da4-4e06-858b-17c9601ddada', timestamp=1746497887.704897), Transaction(sender='CHAIN_ADMIN', receiver='58290', amount=10, id='deab65e8-ca83-4650-baca-8b473a4d760b', timestamp=1746497891.15277),
Transaction(sender='CHAIN_ADMIN', receiver='58292', amount=10, id='2564db99-c0a2-4362-a07f-5b9d79ff4d2f', timestamp=1746497868.675804)}
```

