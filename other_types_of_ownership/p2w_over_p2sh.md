## SegWit over P2SH

Some older wallets understand P2SH addresses but can’t pay a native SegWit address. Wrapping a witness program in P2SH lets the payer use a familiar address format.

When spending that output, the `scriptSig` contains just a push of the witness program. The other spending data goes in the witness.

### P2SH(P2WPKH)

Let’s take the example of P2WPKH over P2SH, also known by the sweet name of **P2SH(P2WPKH)**.

```cs
using NBitcoin;

var key = new Key();
var witnessProgram = key.PubKey.WitHash.ScriptPubKey;
Console.WriteLine(witnessProgram);
Console.WriteLine(witnessProgram.Hash.ScriptPubKey);
```

Put the last two steps on one line and you get `key.PubKey.WitHash.ScriptPubKey.Hash.ScriptPubKey`.

> **Note** That’s quite an awesome line of code.

We can also get the wrapped address directly. Check that it gives us the same output script.

```cs
var network = Network.RegTest;
var address = key.GetAddress(ScriptPubKeyType.SegwitP2SH, network);
Console.WriteLine(address.ScriptPubKey == witnessProgram.Hash.ScriptPubKey); // True
```

### P2SH(P2WSH)

This time we have two scripts to keep track of. The **witness script** describes the conditions for spending. Its SHA-256 hash goes into the version 0 witness program. That program in turn serves as the **P2SH redeem script**.

```cs
var witnessScript = key.PubKey.ScriptPubKey;
var redeemScript = witnessScript.WitHash.ScriptPubKey;
var paymentScript = redeemScript.Hash.ScriptPubKey;
Console.WriteLine(paymentScript);
```

If the brackets in P2SH(P2WSH) are starting to make your head spin, read them from the inside out. NBitcoin can handle the nesting once you give it the original witness script.

![A ScriptCoin combines the coin and the script needed to spend it](../assets/ScriptCoin.png)

```cs
var received = network.CreateTransaction();
received.Outputs.Add(Money.Satoshis(100_000), paymentScript);
var coin = received.Outputs.AsCoins().Single().ToScriptCoin(witnessScript);
var builder = network.CreateTransactionBuilder()
    .AddCoins(coin)
    .AddKeys(key)
    .Send(new Key().PubKey.WitHash, Money.Satoshis(99_000))
    .SendFees(Money.Satoshis(1_000));
var payment = builder.BuildTransaction(true);

Console.WriteLine(builder.Verify(payment)); // True
Console.WriteLine(payment.Inputs[0].ScriptSig);
Console.WriteLine(payment.Inputs[0].WitScript);
```

Compare the input with our [native P2WSH spend](p2wsh_pay_to_witness_script_hash.md). Can you spot the extra push in `scriptSig`? See the [P2SH witness program examples in BIP 141](https://bips.dev/141/).

<!-- navigation -->

---

[← Previous](p2wsh_pay_to_witness_script_hash.md) · [Contents](../SUMMARY.md) · [Next →](arbitrary.md)
