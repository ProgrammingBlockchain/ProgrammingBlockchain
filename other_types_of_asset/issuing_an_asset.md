## Issuing an asset

Let’s bring back the book’s imaginary currency, **BlockchainProgramming coins**. In the original experiment a reader earned a coin for supporting the book and a bonus for saying something nice. We’ll issue ten to Nicolas in a local test.

### The issuance coin

In [Open Assets](https://github.com/OpenAssets/open-assets-protocol/blob/master/specification.mediawiki), the script of the first previous output being spent determines the asset ID for an issuance. That’s how we tie the asset to a particular issuer.

Make a practice output controlled by the book’s key. Wrap the coin in an `IssuanceCoin` to tell the builder what we intend to do.

```cs
using NBitcoin;
using NBitcoin.OpenAsset;

var network = Network.RegTest;
var bookKey = new Key();
var book = bookKey.GetAddress(ScriptPubKeyType.Legacy, network);
var funding = network.CreateTransaction();
funding.Outputs.Add(Money.Satoshis(2_000_000), book.ScriptPubKey);

var issuance = new IssuanceCoin(funding.Outputs.AsCoins().Single());
Console.WriteLine(issuance.AssetId == new AssetId(book)); // True
```

### Give Nicolas ten coins

```cs
var nicoKey = new Key();
var nico = nicoKey.GetAddress(ScriptPubKeyType.Legacy, network);
var builder = network.CreateTransactionBuilder()
    .AddKeys(bookKey)
    .AddCoins(issuance)
    .IssueAsset(nico, new AssetMoney(issuance.AssetId, 10))
    .SendFees(Money.Satoshis(10_000))
    .SetChange(book);

var tx = builder.BuildTransaction(true);
Console.WriteLine(builder.Verify(tx)); // True
foreach (var output in tx.Outputs)
    Console.WriteLine($"{output.Value.Satoshi} sat  {output.ScriptPubKey}");
```

Look for the output with `OP_RETURN`. It carries the **marker** that tells a wallet how to interpret the quantities assigned to the other outputs.

![An Open Assets marker contains a tag, version, quantities and metadata](../assets/ColorMaker.png)

The asset quantity is ten. The bitcoin amount in Nicolas’s output is measured in satoshis. These are two different balances. The optional metadata can point to an asset definition, which we’ll revisit in [Ricardian contracts](ricardian_contracts.md).

### What did the wallet see?

In the original experiment the book and Nicolas shared a wallet. Bitcoin Core showed the bitcoin effect of the transaction.

![The original transaction in Bitcoin Core](../assets/NicoWallet.png)

An Open Assets wallet such as Coinprism also understood the marker.

![The historical Coinprism view of the issued asset](../assets/Coinprism.png)

A wallet unaware of Open Assets can accidentally destroy an asset by spending its bitcoin output without preserving the marker information. That’s why Open Assets had its own way of displaying a recipient address.

```cs
Console.WriteLine(nico.ToColoredAddress());
```

> **Exercise** Issue twelve coins instead of ten. Which output script changes?

<!-- navigation -->

---

[← Previous](colored_coins.md) · [Contents](../SUMMARY.md) · [Next →](transfer_an_asset.md)
