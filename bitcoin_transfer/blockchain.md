## Blockchain

We’ve learned how to identify an output by its transaction ID and index. But what stops someone from inventing a transaction, pointing to one of its outputs and claiming a fortune?

A signature alone won’t answer that question. We also need to know which transactions happened, in which order, and whether the output has already been spent.

### From transactions to blocks

A **miner** collects transactions into a candidate block. The block header includes the hash of the previous block’s header and a Merkle root that commits to the transactions in this block. Starting with the **genesis block**, these links form the blockchain.

A **full node** checks each block against Bitcoin’s rules. Among other things, it checks that ordinary inputs refer to unspent outputs, that the spending conditions are met and that the transaction doesn’t create extra money. It removes the spent outputs from its set of **unspent transaction outputs** (UTXOs) and adds the new spendable ones.

That’s why inventing a rich relative who paid you a fortune only works in a console app.

### Confirmations

When a transaction appears in a block on your node’s active chain, it has one **confirmation**. Each block built on top adds another.

Sometimes two miners find blocks almost simultaneously. Different nodes may see different tips for a while. A node follows the valid chain with the most accumulated proof of work. If it changes branches, some payments may lose confirmations or disappear from the active chain. Wallets need to handle these **reorganizations**.

The Blockchain is a database, and you give meaning to its data. As you will soon discover, a bitcoin transaction can bear more information than just bitcoin transfers.

### How does a wallet check a payment?

A [full node](../wallet/full-node.md) validates the blocks. A lighter wallet can check a [Merkle proof](../wallet/spv-node.md) against a block header to see whether a particular transaction was included. That proof alone can’t tell you whether someone has spent the output since.

We’ll come back to the trade-offs when we [build a wallet](../wallet/README.md).

<!-- navigation -->

---

[← Previous](transaction.md) · [Contents](../SUMMARY.md) · [Next →](the_blockchain_is_more_than_just_bitcoin.md)
