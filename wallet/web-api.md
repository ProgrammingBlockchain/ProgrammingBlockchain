## Web APIs and block explorers

A block explorer connects to a node, indexes blockchain data and lets you ask questions such as “Which outputs pay this script?” You can host the index yourself or ask a third party.

![A wallet queries a web service connected to a node](../assets/Wallet-Explorer.png)

A hosted service is convenient. It can also link the addresses you query, omit payments or give you stale information. A service that only watches for incoming payments has no need for your private keys.

### Tracking a shop’s invoices

In [HD wallets](../key_generation/bip_32.md) we gave the shop an extended public key. [NBXplorer](https://github.com/btcpayserver/NBXplorer) can track a branch of that wallet against your own node. Here’s how the pieces fit together.

1. Register the receiving branch and the script type you use.
2. Reserve an unused address for each invoice. Store the address and invoice ID together.
3. Listen for payment notifications and reconcile them with the transaction history after a disconnect.
4. Query the unspent outputs before preparing a payment.
5. Have the signer review the destination, amount, change and fee in the [PSBT](../other_types_of_ownership/multi_sig.md). Record the signed transaction before broadcasting it.

The [NBXplorer API guide](https://github.com/btcpayserver/NBXplorer/blob/master/docs/API.md) covers the endpoints and the `NBXplorer.Client` package. Older editions used QBitNinja and Smartbit. The exercises in this edition run without those services.

### Two payments, one coin

Suppose two requests arrive at the same time. Both ask the index for unspent outputs, and both choose the same coin. Can we catch that before either payment reaches the signer?

Try it in our console app. We’ll use one in-memory collection to represent the coins reserved by this wallet.

```cs
using NBitcoin;
using System.Collections.Concurrent;

var reserved = new ConcurrentDictionary<OutPoint, string>();
var coin = new OutPoint(uint256.One, 0);

Console.WriteLine(reserved.TryAdd(coin, "order-1")); // True
Console.WriteLine(reserved.TryAdd(coin, "order-2")); // False
Console.WriteLine(reserved[coin] == "order-1"); // True
```

The second request must pick another coin or wait. This works only for callers sharing that collection. A service with multiple processes needs a durable, shared reservation, for example a database transaction with a unique constraint on the outpoint. Reserve all the inputs for a payment together.

What happens if the connection drops just after you send a signed transaction? The node might have accepted it. Look up the saved transaction ID and reconcile the wallet’s state before releasing the reservation or building a replacement. Blindly creating another payment with different inputs could pay the same invoice twice.

> **Exercise** Make both requests refer to the same order. How would you return the existing result to a caller who retried after a timeout?

<!-- navigation -->

---

[← Previous](spv-node.md) · [Contents](../SUMMARY.md) · [Home →](../README.md)
