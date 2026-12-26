## Proof of burn and reputation

Imagine a village with two merchants. One has run a bakery on the square for twenty years. The other arrived this morning with a cart full of suspiciously cheap bread. Which one would you trust with a large advance order?

The baker has a reputation to lose. In a peer-to-peer market where a seller can make a new identity in minutes, how might a seller show that walking away from an identity would be expensive?

One [proposal for online markets](https://gist.github.com/dionyziz/e3b296861175e0ebea4b) was **proof of burn**. The seller would deliberately make coins unspendable and associate the transaction with a trading identity.

### An offline experiment

We’ll create a fictional coin with no backing and put its entire value in an `OP_RETURN` output. Do this only with the simulated coin below. A real burn is irreversible.

```cs
using NBitcoin;
using System.Text;

var network = Network.RegTest;
var alice = new Key();
var funding = network.CreateTransaction();
funding.Outputs.Add(Money.Coins(1m), alice.PubKey.Hash);
var coin = funding.Outputs.AsCoins().Single();

var burn = network.CreateTransaction();
burn.Inputs.Add(new TxIn(coin.Outpoint));
var message = Encoding.UTF8.GetBytes("Burnt for Alice Bakery");
var script = TxNullDataTemplate.Instance.GenerateScriptPubKey(message);
burn.Outputs.Add(coin.Amount, script);
burn.Sign(alice.GetWif(network), coin);

Console.WriteLine(burn.Outputs[0].ScriptPubKey.IsUnspendable); // True
```

Compare this with [our first message](../bitcoin_transfer/spend_your_coin.md). We gave that output zero satoshis. Here we gave it the entire coin. Both scripts are unspendable.

### What would that prove?

Even a confirmed burn would only establish that someone destroyed value. Anyone can type “Alice Bakery” into a message. You would still need a way to connect the burn to Alice, and a seller could take many orders before disappearing. A cost paid in the past is no guarantee of a delivery tomorrow.

<!-- navigation -->

---

[← Previous](liquid_democracy.md) · [Contents](../SUMMARY.md) · [Next →](../wallet/README.md)
