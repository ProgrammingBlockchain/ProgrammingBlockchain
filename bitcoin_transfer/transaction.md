## Transaction

Suppose Alice pays you and you later pay Bob. Your wallet uses an **output** of Alice’s transaction as an **input** to yours. The same payment appears on different sides of the two transactions.

| Transaction | Input | Output |
| --- | --- | --- |
| Alice pays you | Points to a coin Alice can spend | Locks a coin to your key |
| You pay Bob | Points to the output Alice created for you | Locks a new coin to Bob’s key |

A transaction can have many inputs and many outputs. Each `TxIn` represents one input and each `TxOut` represents one output. An output can be spent only once, in full. If you owe Bob less than the coin is worth, you can create a second output to return **change** to yourself.

### Read a transaction

Bitcoin Core shows a payment like this.

![Bitcoin Core transaction details](../assets/BitcoinCoreTransaction.png)

What does the underlying data look like? We can inspect a real transaction without installing a block explorer or downloading the blockchain. NBitcoin ships with Bitcoin’s first block, the **genesis block**.

```cs
using NBitcoin;

var network = Network.Main;
var transaction = network.GetGenesis().Transactions[0];
Console.WriteLine(transaction.GetHash());
Console.WriteLine(transaction.IsCoinBase); // True
Console.WriteLine(transaction.Inputs.Count); // 1
Console.WriteLine(transaction.Outputs.Count); // 1
```

The first line is the transaction ID, or **txid**. You should get the same result every time.

```text
4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b
```

The txid comes from hashing the serialized transaction twice with SHA-256, excluding any [SegWit witness data](https://bips.dev/141/). Try serializing the transaction and reading it back.

```cs
string hex = transaction.ToHex();
var copy = Transaction.Parse(hex, network);
Console.WriteLine(copy.GetHash() == transaction.GetHash()); // True
```

### Output and outpoint

![A TxOut contains a value and a scriptPubKey](../assets/TxOut.png)

A `TxOut` holds an amount and a script that specifies how the output can be spent.

```cs
TxOut output = transaction.Outputs[0];
Console.WriteLine(output.Value.Satoshi); // 5000000000
Console.WriteLine(output.ScriptPubKey);
Console.WriteLine(output.ScriptPubKey.GetDestinationAddress(network) == null); // True
```

That’s 50 BTC. This script contains a public key followed by `OP_CHECKSIG`. We’ll look at [pay to public key](../other_types_of_ownership/p2pk[h]_pay_to_public_key_[hash].md) later. The genesis reward is a special case and can’t be spent.

![An OutPoint identifies an output by transaction ID and index](../assets/OutPoint.png)

An **outpoint** tells us *which* output we mean. It pairs the transaction ID with the output’s zero-based position. Even if two outputs pay the same amount to the same address, their indices distinguish them.

```cs
var outpoint = new OutPoint(transaction.GetHash(), 0);
Console.WriteLine(outpoint.Hash);
Console.WriteLine(outpoint.N); // 0
```

### Input

![A TxIn refers to a previous output](../assets/TxIn.png)

An ordinary `TxIn` points to a previous output through `PrevOut`. To find the amount being spent, look up that output. The input itself doesn’t contain the amount.

So where did the first transaction get its coins?

```cs
TxIn input = transaction.Inputs[0];
Console.WriteLine(input.PrevOut.IsNull); // True
```

The first transaction in each block is a **coinbase transaction**. Its special input has no previous output. The miner can claim up to the block subsidy plus the fees from the block’s other transactions.

### Where’s the fee?

For an ordinary transaction, add up the values of the previous outputs it spends and subtract the values of the new outputs it creates. The difference is the **transaction fee**. There’s no separate fee field.

Take the original [transaction from the book](https://mempool.space/tx/f13dc48fb035bbf0a6e989a26b3ecb57b84f85e0836e777d6edf60d87a4a2d94). Its nine inputs spent 13.19703492 BTC in total. Its one output paid 13.19683492 BTC.

Here’s how that transaction looked in QBitNinja. All that blue for a transaction with just one output!

![The original QBitNinja reply with the raw transaction selected in blue](../assets/RawTx.png)

```cs
var spent = Money.Coins(13.19703492m);
var paid = Money.Coins(13.19683492m);
Console.WriteLine((spent - paid).Satoshi); // 20000
```

> **Exercise** Suppose the transaction paid a second output of 15,000 satoshis without changing anything else. How much would the miner collect from it? In [Spend your coin](spend_your_coin.md) we’ll have NBitcoin calculate the fee from the actual outputs.

<!-- navigation -->

---

[← Previous](private_key.md) · [Contents](../SUMMARY.md) · [Next →](blockchain.md)
