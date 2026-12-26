---
description: VINU allocation, supply schedule and contract ownership
---

# Tokenomics

Vita Inu launched on 15 November 2021 with an initial supply of **1 quadrillion VINU** (1,000,000,000,000,000). The distribution plan allocated 10% of that supply, or 100 trillion VINU, to scheduled burns.

{% hint style="success" %}
**100% Circulating Supply**

By 2024, the distribution plan had released all VINU allocated for circulation. No scheduled unlocks remain.
{% endhint %}

{% hint style="success" %}
**No Mint**

The BNB Smart Chain (BSC) contract restricts `mint(uint256)` to its owner. Since ownership has been renounced, no one can mint more VINU on BSC. The VinuChain (VC) contract has no public mint function.
{% endhint %}

{% hint style="success" %}
**Renounced Contract**

The BSC contract reports the zero address (`0x0000000000000000000000000000000000000000`) as its owner. The VinuChain (VC) contract has no `owner()` function.
{% endhint %}

## VINU contracts

* **BNB Smart Chain (BSC)** [`0xfebe8c1ed424dbf688551d4e2267e7a53698f0aa`](https://bscscan.com/token/0xfebe8c1ed424dbf688551d4e2267e7a53698f0aa)
* **VinuChain (VC)** [`0x00c1e515ea9579856304198efb15f525a0bb50f6`](https://mainnet.vinuexplorer.org/token/0x00c1e515ea9579856304198efb15f525a0bb50f6)

## Initial allocation

<figure><img src="../.gitbook/assets/image.png" alt="Donut chart of the initial VINU allocation. The percentages are listed below."><figcaption></figcaption></figure>

| Allocation | Share of initial supply |
| --- | ---: |
| Presale | 10% |
| Team | 25% |
| DAO reserves | 25% |
| Scheduled burns | 10% |
| Development | 11% |
| Marketing | 10.5% |
| Staking rewards | 5% |
| Airdrops | 2.5% |
| Voter rewards | 1% |

## Supply schedule

The original release schedule ran from about 250 trillion VINU at launch to 900 trillion VINU by December 2023. Burns can reduce the circulating supply.

<figure><img src="../.gitbook/assets/image (1).png" alt="Stacked area chart of the VINU supply schedule. About 250 trillion VINU were released at launch on 15 November 2021, rising to about 435 trillion by November 2022, 700 trillion in December 2022, when the DAO reserves were released, and 900 trillion by December 2023, after the 100 trillion of scheduled burns."><figcaption></figcaption></figure>
