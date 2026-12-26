## ScriptPubKey

Look inside a transaction and you won’t find the address you typed into your wallet. You’ll find a short program called the **scriptPubKey**. It sets the conditions for spending that output.

![A transaction output contains a locking script](../assets/ScriptPubKey.png)

Let’s use a fixed public key hash this time so you can compare your results with ours.

![A wallet translates an address into a scriptPubKey](../assets/BitcoinAddressToScriptPubKey.png)

```cs
using NBitcoin;

var publicKeyHash = new KeyId("14836dbe7f38c5ac3d49e8d790af808a4ee9edcf");
var testNetAddress = publicKeyHash.GetAddress(Network.TestNet);
var mainNetAddress = publicKeyHash.GetAddress(Network.Main);

Console.WriteLine(mainNetAddress.ScriptPubKey);
Console.WriteLine(testNetAddress.ScriptPubKey);
```

Both lines print the same script.

```text
OP_DUP OP_HASH160 14836dbe7f38c5ac3d49e8d790af808a4ee9edcf OP_EQUALVERIFY OP_CHECKSIG
```

See the hash in the middle? To spend this output you’ll have to supply a public key that matches that hash and a valid signature. The network prefix from the address is nowhere in the script.

We can go the other way too. Once NBitcoin recognizes the script pattern, it can give us an address for the network we choose.

```cs
var paymentScript = publicKeyHash.ScriptPubKey;
var sameMainNetAddress = paymentScript.GetDestinationAddress(Network.Main);
Console.WriteLine(mainNetAddress == sameMainNetAddress); // True
Console.WriteLine(publicKeyHash.Equals(paymentScript.GetDestination())); // True
```

Some scripts have no corresponding address. In that case `GetDestinationAddress` returns `null`. We’ll meet one of those in Bitcoin’s very first transaction.

<!-- navigation -->

---

[← Previous](bitcoin_address.md) · [Contents](../SUMMARY.md) · [Next →](private_key.md)
