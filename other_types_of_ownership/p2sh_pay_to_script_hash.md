## P2SH (Pay to Script Hash)

How do we ask someone to pay Bob, Alice and Satoshi without making them type three public keys into a wallet? [Pay to Script Hash](https://bips.dev/16/) lets us give the payer a short address.

### What the payer sees

Make the same 2-of-3 script we used in [Multisig](multi_sig.md). This time we’ll call it the **redeem script**.

```cs
using NBitcoin;

var network = Network.RegTest;
var bob = new Key();
var alice = new Key();
var satoshi = new Key();

var redeemScript = PayToMultiSigTemplate.Instance.GenerateScriptPubKey(
    2, new[] { bob.PubKey, alice.PubKey, satoshi.PubKey });
Console.WriteLine(redeemScript);
```

Now compare that long script with the payment script and address.

```cs
var paymentScript = redeemScript.Hash.ScriptPubKey;
var address = redeemScript.Hash.GetAddress(network);
Console.WriteLine(paymentScript);
Console.WriteLine(address);
Console.WriteLine(address.ScriptPubKey == paymentScript); // True
```

The output script has the form `OP_HASH160 <20-byte script hash> OP_EQUAL`. A payer can use the address without having to know which keys are involved or how many signatures are required.

![The redeem script is hashed to create the payment script](../assets/RedeemScript.png)

### What the signers need

Suppose we receive a payment to this address. Pay attention to what goes into the output. It contains the **hash** of the redeem script.

```cs
var received = network.CreateTransaction();
received.Outputs.Add(Money.Satoshis(100_000), address.ScriptPubKey);
var coin = received.Outputs.AsCoins().Single();
```

To spend it we need to supply the original redeem script as well as the signatures. We can give NBitcoin both the coin and the script by making a `ScriptCoin`.

```cs
ScriptCoin scriptCoin = coin.ToScriptCoin(redeemScript);
```

![A ScriptCoin combines the Coin with the original redeem script.](../assets/ScriptCoinParts.svg)

For this exercise we have both keys in one program. We can use `TransactionBuilder` to sign in a single step.

```cs
var nico = new Key().GetAddress(ScriptPubKeyType.Segwit, network);
var builder = network.CreateTransactionBuilder()
    .AddCoins(scriptCoin)
    .AddKeys(bob, alice)
    .Send(nico, Money.Satoshis(99_000))
    .SendFees(Money.Satoshis(1_000));
var payment = builder.BuildTransaction(true);
Console.WriteLine(builder.Verify(payment)); // True
Console.WriteLine(payment.Inputs[0].ScriptSig);
```

The redeem script appears in the spending input. Anyone reading that spend can now see the rule Bob, Alice and Satoshi chose.

<!-- navigation -->

---

[← Previous](multi_sig.md) · [Contents](../SUMMARY.md) · [Next →](p2wsh_pay_to_witness_script_hash.md)
