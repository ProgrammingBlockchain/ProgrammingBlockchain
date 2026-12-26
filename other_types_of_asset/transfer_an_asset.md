## Transferring an asset

Now suppose Nicolas wants to send all ten **BlockchainProgramming coins** back to the book. We’ll give him a practice coin with the same two properties as the original payment. It carries ten units of the asset and has a bitcoin value of 600 satoshis.

Start a fresh `Program.cs`. Here we know the asset ID and quantity in advance. In [Unit tests](unit_tests.md) we’ll see how to derive them from the transaction history.

```cs
using NBitcoin;
using NBitcoin.OpenAsset;

var network = Network.RegTest;
var book = new Key().GetAddress(ScriptPubKeyType.Legacy, network);
var assetId = new AssetId(book);
var nicoKey = new Key();
var nico = nicoKey.GetAddress(ScriptPubKeyType.Legacy, network);

var funding = network.CreateTransaction();
funding.Outputs.Add(Money.Satoshis(600), nico.ScriptPubKey);
funding.Outputs.Add(Money.Satoshis(50_000), nico.ScriptPubKey);

var coins = funding.Outputs.AsCoins().ToArray();
var colored = new ColoredCoin(new AssetMoney(assetId, 10), coins[0]);
var forFees = coins[1];
```

The first output carries all the colored coins, but it won’t cover the bitcoin fee. We’ll add Nicolas’s second, ordinary bitcoin output to the builder.

```cs
var builder = network.CreateTransactionBuilder()
    .AddKeys(nicoKey)
    .AddCoins(colored, forFees)
    .SendAsset(book, new AssetMoney(assetId, 10))
    .SetChange(nico)
    .SendFees(Money.Satoshis(1_000));
var tx = builder.BuildTransaction(true);

Console.WriteLine(builder.Verify(tx)); // True
Console.WriteLine(tx);
```

Look at the position of the `OP_RETURN` marker. Open Assets interprets colored outputs **before** the marker as issuances and those **after** it as transfers.

Here’s the receipt from the time we actually did it. Can you find the ten coins in Coinprism? How much did we pay the miner in 2015?

![Coinprism shows ten colored coins changing hands and a fee of 0.0001 BTC](../assets/Coinprism2.png)

> **Exercise** Send four units instead of ten. Find the extra output that returns the remaining six to Nicolas.

<!-- navigation -->

---

[← Previous](issuing_an_asset.md) · [Contents](../SUMMARY.md) · [Next →](unit_tests.md)
