## Custom scripts

With Bitcoin’s script language you can create your own definition of what “ownership” means.

For example, I can give money to whoever knows my date of birth.

I’d also like to be able to spend it myself in case I forget my birthday. Let’s give the redeem script two branches. One accepts a date written as `dd/mm/yyyy`, the other a signature.

Use a made-up date and practice coins. A birthday is easy to guess, and the answer becomes public when someone spends the coin that way.

```cs
using NBitcoin;
using NBitcoin.Crypto;
using System.Text;

var network = Network.RegTest;
var key = new Key();
var answer = Encoding.UTF8.GetBytes("18/07/1988");
var answerHash = Hashes.DoubleSHA256(answer);
var redeemScript = new Script(
    "OP_IF OP_HASH256 " + Op.GetPushOp(answerHash.ToBytes()) + " OP_EQUAL " +
    "OP_ELSE " + key.PubKey.Hash.ScriptPubKey + " OP_ENDIF");
Console.WriteLine(redeemScript);
```

The script reads a value from the stack to decide which branch to run. We’ll select `OP_IF` with `1` and `OP_ELSE` with `0`.

### Make a practice output

Pay the hash of the redeem script and build a transaction that spends the resulting `ScriptCoin`.

```cs
var received = network.CreateTransaction();
received.Outputs.Add(Money.Satoshis(10_000), redeemScript.Hash);
var coin = received.Outputs.AsCoins().Single().ToScriptCoin(redeemScript);

var spending = network.CreateTransaction();
spending.Inputs.Add(new TxIn(coin.Outpoint));
spending.Outputs.Add(Money.Satoshis(9_000), new Key().PubKey.Hash);
var input = spending.Inputs.AsIndexedInputs().Single();
var redeemBytes = Op.GetPushOp(redeemScript.ToBytes());
```

### Answer the puzzle

Push the answer first, then select the first branch, then supply the redeem script. NBitcoin can check this input against the output we made.

```cs
spending.Inputs[0].ScriptSig = new Script(
    Op.GetPushOp(answer), OpcodeType.OP_1, redeemBytes);
Console.WriteLine(input.VerifyScript(coin, out _)); // True
```

### Sign instead

Replace the unlocking script with a signature, the public key and a zero to select the other branch. We’re testing two ways to spend the same coin, one at a time.

```cs
var signature = input.Sign(key, coin);
var proof = PayToPubkeyHashTemplate.Instance.GenerateScriptSig(signature, key.PubKey);
spending.Inputs[0].ScriptSig = proof + OpcodeType.OP_0 + redeemBytes;
Console.WriteLine(input.VerifyScript(coin, out _)); // True
```

> **Exercise** Change the answer you push in the first branch while leaving the hash in the redeem script alone. Does the second branch still work?

<!-- navigation -->

---

[← Previous](p2w_over_p2sh.md) · [Contents](../SUMMARY.md) · [Next →](using_the_transactionbuilder.md)
