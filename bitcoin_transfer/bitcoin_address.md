## Bitcoin address

You give someone a **Bitcoin address** when you want to get paid.

![A Bitcoin address](../assets/BitcoinAddress.png)

Your wallet uses a **private key** to spend the coins sent to that address. Keep the key to yourself.

![A private key](../assets/PrivateKey.png)

Let’s make a fresh key. We can do this without asking anyone’s permission, even with the network cable unplugged.

```cs
using NBitcoin;

Key privateKey = new Key();
```

NBitcoin can calculate the corresponding **public key**.

![A private key produces a public key](../assets/PrivKeyPubKey.png)

```cs
PubKey publicKey = privateKey.PubKey;
Console.WriteLine(publicKey);
```

### One key, two networks

In [project setup](../introduction/project_setup.md) we made a SegWit address for regtest. Now let’s try the older **pay to public key hash** (P2PKH) format. It’s particularly easy to take apart.

![An address depends on the public key and the network](../assets/PubKeyToAddr.png)

```cs
var mainNetAddress = publicKey.GetAddress(ScriptPubKeyType.Legacy, Network.Main);
var testNetAddress = publicKey.GetAddress(ScriptPubKeyType.Legacy, Network.TestNet);
Console.WriteLine(mainNetAddress);
Console.WriteLine(testNetAddress);
```

The mainnet address starts with `1`. The testnet address starts with `m` or `n`. We’ve only formatted the same key twice. Neither call connects to a network. Leave both addresses empty.

### What’s inside?

![A version byte and public key hash become a Base58Check address](../assets/PubKeyHashToBitcoinAddress.png)

A P2PKH address encodes a network-dependent version byte and a 20-byte **public key hash**. Bitcoin uses `RIPEMD160(SHA256(pubkey))` for that hash. Base58Check adds a checksum to catch typing mistakes and leaves out easily confused characters like `0` and `O`.

```cs
var publicKeyHash = publicKey.Hash;
Console.WriteLine(publicKeyHash);
Console.WriteLine(publicKeyHash.GetAddress(Network.Main) == mainNetAddress); // True
Console.WriteLine(publicKeyHash.GetAddress(Network.TestNet) == testNetAddress); // True
```

Notice the difference between the two `GetAddress` calls. With a public key we choose the address type. With a `KeyId` we’ve already chosen P2PKH, so we only supply the network.

> **Tip** Practicing Bitcoin Programming on MainNet makes mistakes more memorable.

> **Exercise** Change `Legacy` to `Segwit` in the first pair of calls. What happens to the prefixes and to the two comparisons?

<!-- navigation -->

---

[← Previous](README.md) · [Contents](../SUMMARY.md) · [Next →](payment_script.md)
