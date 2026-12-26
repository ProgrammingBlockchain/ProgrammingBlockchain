## Multisig

Bob, Alice and Satoshi share a coin. They agree that any two of them can spend it. This is a **2-of-3 multisig**. If Satoshi goes on a long vacation, Bob and Alice can still pay Nicolas.

### Write the rule

Use a fresh [console project](../introduction/project_setup.md) or replace `Program.cs` in the one you already have. We’ll simulate all three keys locally. In practice each signer keeps their own private key.

```cs
using NBitcoin;

var network = Network.RegTest;
var bob = new Key();
var alice = new Key();
var satoshi = new Key();

var scriptPubKey = PayToMultiSigTemplate.Instance.GenerateScriptPubKey(
    2, new[] { bob.PubKey, alice.PubKey, satoshi.PubKey });
Console.WriteLine(scriptPubKey);
```

Read the script from left to right. The first number says how many signatures we need. The second counts the public keys.

```text
2 <Bob’s public key> <Alice’s public key> <Satoshi’s public key> 3 OP_CHECKMULTISIG
```

We’ll use the script directly to make the rule easy to see. The following sections show how to give the payer a shorter address.

### Prepare the payment

Let’s make another practice coin. This time we’ll give the funding transaction a dummy input so it can travel with the payment and be read back by each signer.

```cs
var received = network.CreateTransaction();
received.Inputs.Add(new TxIn(new OutPoint(uint256.One, 0)));
received.Outputs.Add(Money.Satoshis(100_000), scriptPubKey);
Coin coin = received.Outputs.AsCoins().Single();
```

![The coin combines an outpoint with its output](../assets/coin.png)

Nicolas is owed 99,000 satoshis. The remaining 1,000 will pay the fee. We’ll put the unsigned transaction and the information needed to sign it into a **partially signed Bitcoin transaction** (PSBT), the format defined in [BIP 174](https://bips.dev/174/).

```cs
var nico = new Key().GetAddress(ScriptPubKeyType.Segwit, network);
var builder = network.CreateTransactionBuilder()
    .AddCoins(coin)
    .Send(nico, Money.Satoshis(99_000))
    .SendFees(Money.Satoshis(1_000));

var proposal = builder.BuildPSBT(false).AddTransactions(received);
string request = proposal.ToBase64();
```

For this legacy input we include the full previous transaction. That lets each signer check the output against its transaction ID. Each signer should also check the destination, amount and fee against what they agreed to pay.

### Pass it from Alice to Bob

Alice reads the request and signs it. Only her key is available in this step.

```cs
var aliceCopy = PSBT.Parse(request, network);
aliceCopy.SignWithKeys(alice);
Console.WriteLine(aliceCopy.Inputs[0].PartialSigs.Count); // 1
string reply = aliceCopy.ToBase64();
```

Bob opens **Alice’s reply**, adds his own signature and finalizes the transaction.

```cs
var bobCopy = PSBT.Parse(reply, network);
bobCopy.SignWithKeys(bob);
Console.WriteLine(bobCopy.Inputs[0].PartialSigs.Count); // 2

var payment = bobCopy.Finalize().ExtractTransaction();
Console.WriteLine(builder.Verify(payment)); // True
```

### What if they both sign at once?

Suppose Bob signs the original request while Alice is still working on hers.

![Bob adds his signature to the unsigned payment using his own key](../assets/bobSigned.png)

In the meantime, Alice has done exactly the same thing.

![Alice adds her signature to her own copy of the payment](../assets/aliceSigned.png)

And now? We have two copies of the same transaction. Neither one can spend the coin!

![The two partial signatures come together in the fully signed transaction](../assets/fullySigned.png)

`Combine` brings the signatures together before we finalize.

```cs
var bobOnly = PSBT.Parse(request, network).SignWithKeys(bob);
var combined = PSBT.Parse(reply, network).Combine(bobOnly);
Console.WriteLine(combined.Inputs[0].PartialSigs.Count); // 2
var parallelPayment = combined.Finalize().ExtractTransaction();
Console.WriteLine(builder.Verify(parallelPayment)); // True
```

The PSBT is what the signers exchange. The extracted transaction is what a wallet would send to a node. These examples stay offline because our funding input is fictional.

> **Exercise** Have Satoshi sign instead of Bob. Then try combining two copies of Alice’s reply. How many distinct signatures do you get?

How can you expect a user who has no clue about Bitcoin to pay to a complicated multisig script containing Alice’s, Bob’s and Satoshi’s public keys?

Don’t you think it would be cool if we could represent such a `scriptPubKey` as easily and concisely as a regular Bitcoin address?

[We can.](p2sh_pay_to_script_hash.md)

<!-- navigation -->

---

[← Previous](p2wpkh_pay_to_witness_public_key_hash.md) · [Contents](../SUMMARY.md) · [Next →](p2sh_pay_to_script_hash.md)
