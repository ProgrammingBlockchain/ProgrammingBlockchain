## P2PK and P2PKH

### P2PKH recap

A **pay to public key hash** (P2PKH) address encodes the hash of a public key along with a network prefix and checksum. Let’s ask NBitcoin to turn one into a locking script and back again.

```cs
using NBitcoin;

var key = new Key();
var publicKeyHash = key.PubKey.Hash;
var bitcoinAddress = publicKeyHash.GetAddress(Network.Main);
var scriptPubKey = bitcoinAddress.ScriptPubKey;
Console.WriteLine(publicKeyHash);
Console.WriteLine(bitcoinAddress);
Console.WriteLine(scriptPubKey);

var sameBitcoinAddress = scriptPubKey.GetDestinationAddress(Network.Main);
Console.WriteLine(sameBitcoinAddress == bitcoinAddress); // True
```

### P2PK

What about the [genesis block](../bitcoin_transfer/transaction.md)? We saw earlier that its first output had no corresponding address.

```cs
var genesis = Network.Main.GetGenesis();
var firstScript = genesis.Transactions[0].Outputs[0].ScriptPubKey;
Console.WriteLine(firstScript.GetDestinationAddress(Network.Main) == null); // True
Console.WriteLine(firstScript);
Console.WriteLine(firstScript.GetDestinationPublicKeys().Single());
```

The script contains the public key itself followed by `OP_CHECKSIG`. We call this **pay to public key** (P2PK).

![A public key and a public key hash lead to different scripts](../assets/PPKH.png)

Let’s print both scripts for the key we made at the top of the page.

```cs
Console.WriteLine(key.PubKey.ScriptPubKey);
Console.WriteLine(key.PubKey.Hash.ScriptPubKey);
```

```text
<public key> OP_CHECKSIG
OP_DUP OP_HASH160 <20-byte public key hash> OP_EQUALVERIFY OP_CHECKSIG
```

To spend the first output, the owner supplies a signature. To spend the second, the owner supplies both a signature and the public key that matches the hash.

> **Exercise** ([nopara73](https://adamficsor.com/)) While reading this chapter I found the abbreviations (P2PK, P2PKH, P2W, etc.) very confusing.
> My trick was to force myself to pronounce the terms fully every time I encountered them during the following lessons. Suddenly everything made much more sense. I recommend you to do the same.

<!-- navigation -->

---

[← Previous](README.md) · [Contents](../SUMMARY.md) · [Next →](p2wpkh_pay_to_witness_public_key_hash.md)
