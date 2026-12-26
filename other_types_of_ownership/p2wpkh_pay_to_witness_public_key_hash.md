## P2WPKH (Pay to Witness Public Key Hash)

In the [payment we signed by hand](../bitcoin_transfer/spend_your_coin.md), the signature and public key went into `scriptSig`. With **Segregated Witness** (SegWit), a native P2WPKH spend puts them in a separate part of the transaction called the **witness**. The `scriptSig` stays empty.

[BIP 141](https://bips.dev/141/) defines two identifiers. The **txid** excludes witness data. The **wtxid** includes it. Changing the witness alone leaves the outpoints that refer to this transaction unchanged.

![The transaction ID excludes the witness containing the signatures](../assets/segwit.png)

### Compare the outputs

Let’s use the same public key for both kinds of payment.

```cs
using NBitcoin;

var key = new Key();
Console.WriteLine(key.PubKey.Hash.ScriptPubKey);
Console.WriteLine(key.PubKey.WitHash.ScriptPubKey);
```

The two scripts contain the same 20-byte public key hash. Here’s one run.

```text
OP_DUP OP_HASH160 0067c8970e65107ffbb436a49edd8cb8eb6b567f OP_EQUALVERIFY OP_CHECKSIG
0 0067c8970e65107ffbb436a49edd8cb8eb6b567f
```

In the second script the first value is the **witness version**. The second is the **witness program**, in this case the public key hash.

### Look inside a signed input

We’ll use a practice coin and ask NBitcoin to sign it. Look for the public key and signature in `WitScript`.

```cs
var network = Network.RegTest;
var funding = network.CreateTransaction();
funding.Outputs.Add(Money.Satoshis(100_000), key.PubKey.WitHash);
var coin = funding.Outputs.AsCoins().Single();
var builder = network.CreateTransactionBuilder()
    .AddCoins(coin)
    .AddKeys(key)
    .Send(new Key().PubKey.WitHash, Money.Satoshis(99_000))
    .SendFees(Money.Satoshis(1_000));
var payment = builder.BuildTransaction(true);

Console.WriteLine(builder.Verify(payment)); // True
Console.WriteLine(payment.Inputs[0].ScriptSig.Length); // 0
Console.WriteLine(payment.Inputs[0].WitScript.PushCount); // 2
Console.WriteLine(payment.Inputs[0].WitScript);
Console.WriteLine(payment.GetHash() == payment.GetWitHash()); // False
```

> **Exercise** Change the funding output from `key.PubKey.WitHash` to `key.PubKey.Hash`. Which parts of the spending input change?

<!-- navigation -->

---

[← Previous](p2pk[h]_pay_to_public_key_[hash].md) · [Contents](../SUMMARY.md) · [Next →](multi_sig.md)
