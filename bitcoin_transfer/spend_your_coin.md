## Spend your coin

Remember the [pizza, sushi and coffee](../introduction/crowdfunding_this_book.md)? Time to feed Nicolas.

Here was the deal. You’d write a transaction by hand, send a little money to Nicolas’s “Coffee and Sushi Wallet” and leave us a message. Your message would appear in the **Hall of the Makers**, ordered by generosity. This would keep Nicolas fed and compliant while writing the rest of the book.

We’ll do the whole thing with practice coins. Nicolas will have to buy his own lunch.

Use a fresh `Program.cs` in the [console project](../introduction/project_setup.md). Copy the blocks in order. The coins and keys exist only in this program. You won’t need a faucet, a block explorer or a wallet.

### From where?

Imagine someone has just paid you. We’ll stand in for their wallet by creating a practice transaction called `received`. It has two outputs. The first belongs to somebody else.

```cs
using NBitcoin;

var network = Network.RegTest;
var myKey = new Key();
var myAddress = myKey.GetAddress(ScriptPubKeyType.Legacy, network);
var somebodyElse = new Key();

var received = network.CreateTransaction();
received.Outputs.Add(Money.Satoshis(25_000), somebodyElse.PubKey.Hash);
received.Outputs.Add(Money.Satoshis(100_000), myAddress.ScriptPubKey);
```

We’ve left out the funding inputs on purpose. This transaction has never been mined and can’t fund a real payment. It gives us everything we need to practice spending an output locally.

How do we pick **our** coin? Look for the output whose script matches our address. We know there’s exactly one in this example.

```cs
Coin coin = received.Outputs.AsCoins()
    .Single(c => c.TxOut.ScriptPubKey == myAddress.ScriptPubKey);

Console.WriteLine(coin.Outpoint.N); // 1
Console.WriteLine(coin.Amount.Satoshi); // 100000
```

The index is `1` because we count from zero. A `Coin` pairs that output with its outpoint. A real wallet also checks that the output is still unspent.

Now start a **new** transaction. Its input points back to the coin we just found.

```cs
var payment = network.CreateTransaction();
payment.Inputs.Add(new TxIn(coin.Outpoint));
```

### To where?

See the three little yellow fellows on the right? That’s the Hall of the Makers. We’ll pay 40,000 satoshis to the book.

![A 100,000 satoshi input pays 40,000 to the book, returns 53,000 in change and leaves 7,000 for the miner](../assets/SpendTx.png)

And see the little red miner at the bottom? Before you read any further, how many outputs do you think we’ll need to pay Nicolas, ourselves and the miner?

### How much?

We have to spend the whole coin. One bitcoin is 100,000,000 satoshis, so the 0.001 BTC in the drawing is our 100,000 satoshis. How do we get our change back?

Let’s use a fresh key for Nicolas and another for our change. We’ll use the fee in the diagram so the numbers are easy to check. A real wallet would estimate a fee based on the transaction’s virtual size and the going fee rate.

```cs
var nicolas = new Key();
var changeKey = new Key();
var price = Money.Satoshis(40_000);
var fee = Money.Satoshis(7_000);
var change = coin.Amount - price - fee;

payment.Outputs.Add(price, nicolas.PubKey.Hash);
payment.Outputs.Add(change, changeKey.PubKey.Hash);
Console.WriteLine(change.Satoshi); // 53000
```

Only two! Where’s the miner’s output? There isn’t one. We spent 100,000 satoshis and created outputs worth 40,000 and 53,000. The 7,000 left over is the fee.

### Leave a message

Now add your personal feedback! An `OP_RETURN` output can carry a short message. It’s unspendable, so give it zero satoshis. Feel free to improve on our very impartial choice of words.

```cs
var note = System.Text.Encoding.UTF8.GetBytes("Long live NBitcoin and its makers!");
var script = TxNullDataTemplate.Instance.GenerateScriptPubKey(note);
payment.Outputs.Add(Money.Zero, script);

Console.WriteLine(payment.Inputs.Count); // 1
Console.WriteLine(payment.Outputs.Count); // 3
Console.WriteLine(payment.GetFee(new[] { coin }).Satoshi); // 7000
```

Your message will stay in your console. If you’d actually like us to read it, [send it to us here](https://github.com/ProgrammingBlockchain/ProgrammingBlockchain/issues/new).

### Sign and verify

We know which coin we want. Can we spend it? Give NBitcoin the previous output so it knows which script to check. Try verifying before signing.

```cs
var verifier = network.CreateTransactionBuilder().AddCoins(coin);
Console.WriteLine(verifier.Verify(payment)); // False
```

Now sign with the key that matches the previous output. For this P2PKH payment, NBitcoin fills `ScriptSig` with a signature and the public key.

```cs
payment.Sign(myKey.GetWif(network), coin);
Console.WriteLine(payment.Inputs[0].ScriptSig);
Console.WriteLine(verifier.Verify(payment)); // True
```

Congratulations, you’ve signed your first transaction! The signature checks out against the coin we supplied. That tells us nothing about whether the coin exists on a blockchain. We made it up! A node would also check its own set of unspent outputs before accepting a payment. Nothing here is broadcast.

### What did you sign?

Imagine someone tries to add one satoshi to the price after you sign. Make a copy, change the first output and ask NBitcoin to check it again.

```cs
var altered = Transaction.Parse(payment.ToHex(), network);
altered.Outputs[0].Value += Money.Satoshis(1);
Console.WriteLine(verifier.Verify(altered)); // False
Console.WriteLine(verifier.Verify(payment)); // True
```

> **Exercise** Change the price *before* signing. Which output changes along with it? Predict the new change amount, then run the program again.

<!-- navigation -->

---

[← Previous](the_blockchain_is_more_than_just_bitcoin.md) · [Contents](../SUMMARY.md) · [Next →](proof_of_ownership_as_an_authentication_method.md)
