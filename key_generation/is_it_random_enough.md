## Is it random enough?

Two programs can print completely different numbers each time you run them. Does that mean both are suitable for generating private keys?

The property we care about is **unpredictability**. A clock tick or the position of a mouse can change every time you look and still be a poor source of secret key material. Even a long sequence of random-looking digits tells you very little about how it was generated.

For the exercises, let NBitcoin generate the key.

```cs
using NBitcoin;

var privateKey = new Key();
Console.WriteLine(privateKey.PubKey);
```

Leave the library’s cryptographic random number generator in place. Avoid making your own keys from timestamps, passwords or `System.Random`. Microsoft explains [when to use a cryptographic random number generator](https://learn.microsoft.com/en-us/dotnet/fundamentals/code-analysis/quality-rules/ca5394).

### Protecting an existing key

Generating a key and storing it are two different problems. Some older wallets used [BIP 38](https://bips.dev/38/) to encrypt a single private key under a passphrase. A **key derivation function** turns the passphrase into key material for encryption. It adds work to each attempt to decrypt the record. You still need a good passphrase.

![A passphrase protects an existing private key. The same passphrase recovers it.](../assets/KeyEncryption.svg)

Let’s see how that format works with our throwaway key. The example passphrase is public. Use it only here.

```cs
var secret = privateKey.GetWif(Network.Main);
var encrypted = secret.Encrypt("practice only");
var decrypted = encrypted.GetSecret("practice only");
Console.WriteLine(decrypted.PrivateKey.PubKey == privateKey.PubKey); // True
```

Notice that we compared public keys. There’s no need to print either private key. Also notice what we’ve backed up. If we make another independent key tomorrow, this encrypted record won’t contain it.

<!-- navigation -->

---

[← Previous](README.md) · [Contents](../SUMMARY.md) · [Next →](new_key.md)
