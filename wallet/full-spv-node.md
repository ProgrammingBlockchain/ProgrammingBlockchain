## Full-block SPV

Downloading a block and validating every transaction in it are two different jobs. A wallet can do the first without doing the second.

A **full-block Simplified Payment Verification (SPV)** wallet checks the chain of headers and downloads complete blocks from the time the wallet first had keys. It checks the transaction data against the block’s Merkle root and scans for payments locally. The word *full* here describes what it downloads.

A peer sees which blocks the wallet requests, but the wallet doesn’t have to tell that peer which addresses it is looking for. It still spends bandwidth on blocks that contain no payments to it. And unlike a full node, it relies on others to enforce the transaction rules.

The original edition discussed [Jonas Schnelli’s Bitcoin Core proposal](https://github.com/bitcoin/bitcoin/pull/9483) and [HiddenWallet](https://github.com/WalletWasabi/WalletWasabi/tree/7c2e0903f5fa7d2633a8a0b9540fe68c65f87ca3) as early examples.

Can we check that a block contains one particular transaction without downloading all the others?

<!-- navigation -->

---

[← Previous](pruned-node.md) · [Contents](../SUMMARY.md) · [Next →](spv-node.md)
