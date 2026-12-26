## Unit tests

In the last example we told NBitcoin how many colored coins an output carried. This time let’s work it out from the history of the coin. We’ll keep that history in memory so we can repeat the test without trusting a third-party service.

We’ll start with a practice transaction that gives our two issuers, Gold and Silver, and a customer, Satoshi, one bitcoin each.

```cs
using NBitcoin;
using NBitcoin.OpenAsset;

var network = Network.RegTest;
var gold = new Key();
var silver = new Key();
var alice = new Key();
var satoshi = new Key();

var init = network.CreateTransaction();
init.Inputs.Add(new TxIn()); // A coinbase-style input ends the history here
init.Outputs.Add(Money.Coins(1m), gold.PubKey.Hash);
init.Outputs.Add(Money.Coins(1m), silver.PubKey.Hash);
init.Outputs.Add(Money.Coins(1m), satoshi.PubKey.Hash);
```

### Where does the color come from?

A `ColoredTransaction` tells us which inputs spent assets and which outputs issued or transferred them.

![A colored transaction groups issuances and transfers](../assets/ColoredTransaction.png)

To work that out, `FetchColors` needs access to both the bitcoin transactions and their colored coin history. The `IColoredTransactionRepository` interface brings those two together.

![A colored transaction repository also provides access to the underlying transactions](../assets/IColoredCoinTransactionRepository.png)

When the repository already knows the color of a transaction, it can return it immediately.

![A lookup that finds the color in the repository](../assets/FetchColors.png)

Otherwise NBitcoin looks up the parent transactions and follows the history back until it has enough information to compute the color. The repository can cache the result.

![Following previous outputs to compute the color of a transaction](../assets/FetchColors2.png)

Now let’s put our practice transaction into an in-memory repository and check its color.

```cs
var repo = new NoSqlColoredTransactionRepository();
repo.Transactions.Put(init);
var color = ColoredTransaction.FetchColors(init, repo);
Console.WriteLine(color);
```

The initial transaction has no issuances, transfers or destructions. Let’s issue ten units of gold to Satoshi using the first output, leaving Silver’s output alone.

```cs
var issuance = new IssuanceCoin(init.Outputs.AsCoins().First());
var goldId = issuance.AssetId;
var sendGoldToSatoshi = network.CreateTransactionBuilder()
    .AddCoins(issuance)
    .AddKeys(gold)
    .IssueAsset(satoshi.PubKey.Hash, new AssetMoney(goldId, 10))
    .SetChange(gold.PubKey.Hash)
    .BuildTransaction(true);
repo.Transactions.Put(sendGoldToSatoshi);
color = ColoredTransaction.FetchColors(sendGoldToSatoshi, repo);
var goldCoin = ColoredCoin.Find(sendGoldToSatoshi, color).Single();
Console.WriteLine(goldCoin.Amount.Quantity); // 10
```

### Check the change

Satoshi wants to send four units of gold to Alice. One output will carry her four units and another will return his six. Both need a small bitcoin value. Let’s add the bitcoin from the last output of `init` to cover that cost and the fee.

```cs
var satoshiBtc = init.Outputs.AsCoins().Last();
var sendToAlice = network.CreateTransactionBuilder()
    .AddKeys(satoshi)
    .AddCoins(goldCoin, satoshiBtc)
    .SendAsset(alice.PubKey.Hash, new AssetMoney(goldId, 4))
    .SetChange(satoshi.PubKey.Hash)
    .SendFees(Money.Satoshis(1_000))
    .BuildTransaction(true);
repo.Transactions.Put(sendToAlice);
```

Can the repository tell us where all ten units ended up? Look up each output by script, since a builder may reorder outputs.

```cs
var transfers = ColoredCoin.Find(sendToAlice, repo).ToArray();
var payment = transfers.Single(c => c.ScriptPubKey == alice.PubKey.Hash.ScriptPubKey);
var change = transfers.Single(c => c.ScriptPubKey == satoshi.PubKey.Hash.ScriptPubKey);
Console.WriteLine(payment.Amount.Quantity); // 4
Console.WriteLine(change.Amount.Quantity); // 6

if (payment.Amount != new AssetMoney(goldId, 4) ||
    change.Amount != new AssetMoney(goldId, 6))
    throw new InvalidOperationException("Unexpected gold transfer");
```

> **Exercise** Change the amount sent to Alice and run the test again. The transaction can be valid while the assertion fails. What does the assertion check that the Bitcoin signatures don’t?

You can find more examples in the [NBitcoin test suite](https://github.com/MetacoSA/NBitcoin/tree/master/NBitcoin.Tests).

<!-- navigation -->

---

[← Previous](transfer_an_asset.md) · [Contents](../SUMMARY.md) · [Next →](ricardian_contracts.md)
