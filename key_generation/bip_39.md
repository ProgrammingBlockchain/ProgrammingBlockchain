## Mnemonic words (BIP 39)

As you’ve seen, generating HD keys is easy. Now try copying one by hand. [BIP 39](https://bips.dev/39/) describes how wallets can encode randomness and a checksum as a list of words called a **mnemonic**.

![A hardware wallet](../assets/Trezor.png)

The list of possible words is a **wordlist**. Let’s generate twelve words in English. Keep them in memory for this exercise.

```cs
using NBitcoin;

var words = new Mnemonic(Wordlist.English, WordCount.Twelve);
var root = words.DeriveExtKey("practice only");
```

![The mnemonic and optional passphrase determine the wallet root](../assets/RootKey.png)

The mnemonic and an optional passphrase produce the **seed** used to derive the wallet root. Let’s simulate restoring our practice wallet from the same words.

```cs
var restored = new Mnemonic(words.ToString(), Wordlist.English);
var sameRoot = restored.DeriveExtKey("practice only");
Console.WriteLine(root.Neuter() == sameRoot.Neuter()); // True
```

What if you leave out the passphrase?

```cs
var otherRoot = restored.DeriveExtKey("");
Console.WriteLine(root.Neuter() == otherRoot.Neuter()); // False
```

You get a different wallet without an error. Even a small typo in the passphrase can make a wallet look empty. A device PIN unlocks a device and plays a different role from a BIP 39 passphrase.

> **Exercise** Derive the first receiving address from `root`, `sameRoot` and `otherRoot` using the same path. Which two should match?

<!-- navigation -->

---

[← Previous](bip_32.md) · [Contents](../SUMMARY.md) · [Next →](stealth_address.md)
