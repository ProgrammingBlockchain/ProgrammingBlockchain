## Using the TransactionBuilder

Let’s give `TransactionBuilder` several coins with different spending rules and see how it puts a payment together.

![The builder uses coins and keys to sign a transaction](../assets/SignedTransaction.png)

The builder selects coins, works out what needs to be signed and returns a signed or partially signed transaction. You can also ask it to estimate fees and check the result.

![Inputs to the transaction builder](../assets/TransactionBuilder.png)

1. Gather the coins you want to spend.
2. Supply the keys you control.
3. Specify the payments, the fee and where to send change.
4. Build and sign the transaction.

For signers on different machines, use a [PSBT](multi_sig.md).

Now let’s gather some **Coins**. For that, let us create a fake **transaction** with some funds on it.  
Let’s say that the **transaction** has a **P2PKH**, **P2PK**, and **multi-sig** coin of Bob and Alice.

```cs
using NBitcoin;

// Create a fake transaction
var bob = new Key();
var alice = new Key();

Script bobAlice = 
    PayToMultiSigTemplate.Instance.GenerateScriptPubKey(
        2, 
        bob.PubKey, alice.PubKey);

var init = Network.Main.CreateTransaction();
init.Outputs.Add(Money.Coins(1m), bob.PubKey); // P2PK
init.Outputs.Add(Money.Coins(1m), alice.PubKey.Hash); // P2PKH
init.Outputs.Add(Money.Coins(1m), bobAlice);
```

Now let’s say they want to use the `coins` of this transaction to pay Satoshi.

```cs
var satoshi = new Key();
```  

First they have to get their **Coins**.  

```cs
Coin[] coins = init.Outputs.AsCoins().ToArray();
Coin bobCoin = coins[0];
Coin aliceCoin = coins[1];
Coin bobAliceCoin = coins[2];
```  

Now let’s say `bob` wants to send 0.2 BTC, `alice` 0.3 BTC, and they agree to use `bobAlice` to send 0.5 BTC.

```cs
var builder = Network.Main.CreateTransactionBuilder();
Transaction tx = builder
        .AddCoins(bobCoin)
        .AddKeys(bob)
        .Send(satoshi, Money.Coins(0.2m))
        .SetChange(bob)
        .Then()
        .AddCoins(aliceCoin)
        .AddKeys(alice)
        .Send(satoshi, Money.Coins(0.3m))
        .SetChange(alice)
        .Then()
        .AddCoins(bobAliceCoin)
        .AddKeys(bob, alice)
        .Send(satoshi, Money.Coins(0.5m))
        .SetChange(bobAlice)
        .SendFees(Money.Coins(0.0001m))
        .BuildTransaction(sign: true);
```  

Now verify the signatures against the example coins. We invented the funding transaction, so this payment stays offline.

```cs
Console.WriteLine(builder.Verify(tx)); // True
```  

The nice thing about this model is that it works the same way for **P2SH, P2WSH, P2SH(P2WSH)**, and **P2SH(P2WPKH)** except you need to create `ScriptCoin`.

![Combining a coin with the redeem script to form a ScriptCoin](../assets/ScriptCoinFromCoin.png)

```cs
init = Network.Main.CreateTransaction();
init.Outputs.Add(Money.Coins(1.0m), bobAlice.Hash);

coins = init.Outputs.AsCoins().ToArray();
ScriptCoin bobAliceScriptCoin = coins[0].ToScriptCoin(bobAlice);
```  

Then the signature:  

```cs
builder = Network.Main.CreateTransactionBuilder();
tx = builder
        .AddCoins(bobAliceScriptCoin)
        .AddKeys(bob, alice)
        .Send(satoshi, Money.Coins(0.9m))
        .SetChange(bobAlice.Hash)
        .SendFees(Money.Coins(0.0001m))
        .BuildTransaction(true);
Console.WriteLine(builder.Verify(tx)); // True
```

Earlier editions also used `StealthCoin` here. That API is absent from the NBitcoin version used in this book. Remember the scan key from the [Dark Wallet case study](../key_generation/stealth_address.md)? Here it is again in the original drawing.

![The original StealthCoin used the transaction, the scan key and the stealth address](../assets/StealthCoin.png)

<!-- navigation -->

---

[← Previous](arbitrary.md) · [Contents](../SUMMARY.md) · [Next →](../other_types_of_asset/README.md)
