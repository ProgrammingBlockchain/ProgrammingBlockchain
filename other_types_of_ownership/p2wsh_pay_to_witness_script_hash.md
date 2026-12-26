## P2WSH (Pay to Witness Script Hash)

In [P2SH](p2sh_pay_to_script_hash.md) the payment script contains a 20-byte hash of the redeem script. In **P2WSH** the payment script contains witness version zero followed by a 32-byte SHA-256 hash of the witness script.

Let’s look at both versions for the same simple script.

```cs
using NBitcoin;

var key = new Key();
var script = key.PubKey.ScriptPubKey;
Console.WriteLine(script.Hash.ScriptPubKey);
Console.WriteLine(script.WitHash.ScriptPubKey);
```

The hashes in your output will differ, but the shapes of the two scripts should match these.

```text
OP_HASH160 10f400e996c34410d02ae76639cbf64f4bdf2def OP_EQUAL
0 e4d3d21bab744d90cd857f56833252000ac0fade318136b713994b9319562467
```

When we spend a native P2WSH output, the `scriptSig` is empty. The witness holds the arguments followed by the witness script itself. Here that means a signature followed by the script that checks it.

Let’s try it with a practice payment. Just as with P2SH, we give NBitcoin the underlying script through `ToScriptCoin`.

```cs
var network = Network.RegTest;
var received = network.CreateTransaction();
received.Outputs.Add(Money.Satoshis(100_000), script.WitHash);
var coin = received.Outputs.AsCoins().Single().ToScriptCoin(script);

var builder = network.CreateTransactionBuilder()
    .AddCoins(coin)
    .AddKeys(key)
    .Send(new Key().PubKey.WitHash, Money.Satoshis(99_000))
    .SendFees(Money.Satoshis(1_000));
var payment = builder.BuildTransaction(true);
Console.WriteLine(builder.Verify(payment)); // True
Console.WriteLine(payment.Inputs[0].ScriptSig.Length); // 0
Console.WriteLine(payment.Inputs[0].WitScript.PushCount); // 2
```

<!-- navigation -->

---

[← Previous](p2sh_pay_to_script_hash.md) · [Contents](../SUMMARY.md) · [Next →](p2w_over_p2sh.md)
