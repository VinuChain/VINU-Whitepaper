---
description: An EVM-compatible L1 that refunds gas fees to eligible stakers
---

# VinuChain (VC)

VinuChain (VC) is an EVM-compatible Layer 1 blockchain started by the founders of Vita Inu (VINU).

1. **Architecture**

   The network uses a directed acyclic graph (DAG) and supports Ethereum tools and smart contracts through the Ethereum Virtual Machine (EVM).

2. **Consensus**

   VinuChain (VC) uses Proof of Stake (PoS) with [Lachesis consensus](https://vinu.gitbook.io/vinuchain/whitepaper/whitepaper/consensus-mechanism). PoS avoids the energy-intensive mining used in Proof of Work (PoW), which can reduce the network’s carbon footprint. The Vinu Foundation described one-second finality in its [2023 launch announcement](https://medium.com/vinuchain/unveiling-vinuchain-the-pioneering-feeless-evm-compatible-layer-1-8dc154368aac).

3. **Determinably feeless transactions**

   Senders pay gas up front. If they meet the minimum VC stake in the Payback contract, the chain refunds the fee in the same transaction, up to their [available quota](https://vinu.gitbook.io/vinuchain/technical-docs/smart-contracts/feeless-transactions). They pay any amount above that quota. When the base fee exceeds the network’s congestion threshold, refunds stop.

4. **Proof of Liquidity (PoL)**

   The Foundation used this term at launch for the network’s anti-spam mechanism. Each refund draws down the sender’s quota, limiting how many transactions qualify for a refund.

5. **Throughput**

   The goal is up to 5,000 transactions per second.

6. **VC coin**

   VC is the native coin. It pays for gas and is used for governance.

7. **Use cases**

   P2P payments and remittances, microtransactions, supply chain management, decentralized applications (dApps), and gaming.
