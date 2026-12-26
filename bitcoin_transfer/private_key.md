## Private key

How does one wallet hand a private key to another? One format you’ll encounter in older wallets is **Wallet Import Format** (WIF). NBitcoin calls this representation a `BitcoinSecret`.

![WIF encodes the network prefix, private key and optional compression marker with Base58Check](../assets/WalletImport.svg)

WIF uses Base58Check to encode the key, a network prefix and, for compressed public keys, a marker. Anyone who can read the string can use the key. Keep it out of logs, screenshots and source control.

Let’s export a throwaway key and import it again, entirely in memory.

```cs
using NBitcoin;

var privateKey = new Key();
BitcoinSecret secret = privateKey.GetWif(Network.RegTest);
string wif = secret.ToString();

var imported = new BitcoinSecret(wif, Network.RegTest);
Key samePrivateKey = imported.PrivateKey;
Console.WriteLine(samePrivateKey.PubKey == privateKey.PubKey); // True
```

### Can you do the same thing with an address?

Take a legacy P2PKH address and see how much of the original key we can get back.

```cs
var publicKey = privateKey.PubKey;
var address = publicKey.GetAddress(ScriptPubKeyType.Legacy, Network.RegTest);
var parsed = BitcoinAddress.Create(address.ToString(), Network.RegTest);
Console.WriteLine(publicKey.Hash.Equals(parsed.ScriptPubKey.GetDestination())); // True
Console.WriteLine(parsed.ScriptPubKey.GetDestinationPublicKeys().Length); // 0
```

The address gives us the **hash** of the public key. The full public key only appears in the usual P2PKH spend when the owner supplies it alongside the signature. This is why you can give out an address while keeping the WIF secret.

> **Exercise** Make a second `Key` and compare its public key hash with the destination above. Which key could you use to spend an output paying to `address`? We’ll try this with practice coins in [Spend your coin](spend_your_coin.md).

<!-- navigation -->

---

[← Previous](payment_script.md) · [Contents](../SUMMARY.md) · [Next →](transaction.md)
