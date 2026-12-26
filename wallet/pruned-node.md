## Pruned node

What if your laptop can validate the blockchain but doesn’t have room to keep every block?

A **pruned node** checks blocks as a full node does. It also keeps the current set of unspent outputs. Once it no longer needs older block and undo data for normal operation, it can delete them to save space.

For instance, this line in Bitcoin Core’s configuration requests an automatic pruning target of 5,000 MiB for block and undo files.

```ini
prune=5000
```

The whole data directory will be larger. The chain state, indexes and wallet files take space too. Run `bitcoind -help` and read the `-prune` option for your version before changing an existing node.

### The catch for wallets

Imagine restoring a wallet that first received a payment five years ago. Your pruned node may know that the output is still unspent but no longer have the block you need to reconstruct the wallet’s history. A rescan that needs those blocks can require downloading them again.

> **Exercise** Which would you choose for a new shop that only needs to watch future invoices? What changes if you’re building a block explorer that serves every transaction since the genesis block?

<!-- navigation -->

---

[← Previous](full-node.md) · [Contents](../SUMMARY.md) · [Next →](full-spv-node.md)
