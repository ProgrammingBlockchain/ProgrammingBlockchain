## Proof of burn and reputation

Imagine yourself in the Middle Ages. You live in a small village with several local merchants. One day a traveling merchant comes to your village and offers to sell you bread at an unbelievably low price compared to the local baker’s.

The baker invested in a nice store on the square. Unhappy customers can easily ruin her. The traveling merchant can pack up his cart tonight and start all over again tomorrow in the next village.

On the internet, where creating an identity is so cheap, all merchants are potentially like our traveling merchant from the Middle Ages.

So how can a buyer trust the traveling merchant? One idea was to check how much he’d invested in his reputation.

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
