---
description: An EVM-compatible L1 that refunds gas fees to eligible stakers
---

# VinuChain (VC)

VinuChain (VC) is an EVM-compatible Layer 1 blockchain started by the founders of Vita Inu (VINU).

1. **Architecture**

   The network uses a directed acyclic graph (DAG) and supports Ethereum tools and smart contracts through the Ethereum Virtual Machine (EVM).

2. **Consensus**

   It uses Proof of Stake (PoS), with one-second finality. PoS needs no energy-intensive mining, so its carbon footprint is lower than that of Proof of Work (PoW) chains.

3. **Determinably feeless transactions**

   Every transaction pays its gas fee up front. If the sender has at least the minimum VC stake in the Payback contract, the chain refunds the fee in the same transaction, up to a quota based on the stake. Without that stake, above the quota, or when the network is congested, the normal fee applies. See [Feeless Transactions](https://vinu.gitbook.io/vinuchain/technical-docs/smart-contracts/feeless-transactions).

4. **Proof of Liquidity (PoL)**

   An anti-spam mechanism, because spam attacks are common on networks with low or no fees.

5. **Throughput**

   The goal is up to 5,000 transactions per second.

6. **VC coin**

   VC is the native coin. It pays for gas and is used for governance.

7. **Use cases**

   P2P payments and remittances, microtransactions, supply chain management, decentralized applications (dApps), and gaming.
