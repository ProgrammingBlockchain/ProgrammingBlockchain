## Proof of ownership as an authentication method

Suppose someone says, “That’s my address.” How could you check their claim without asking them to move any coins?

Ask them to sign a message you choose. A signature is evidence that someone can satisfy the signing conditions for the address. You’ll still need a reason to connect that signer to a particular person.

### Try it with a fresh key

We’ll play both roles. The verifier makes up a fresh challenge. The signer uses [BIP 322](https://bips.dev/322/) to sign it for a SegWit address.

```cs
using NBitcoin;
using NBitcoin.BIP322;

var key = new Key();
var address = key.GetAddress(ScriptPubKeyType.Segwit, Network.RegTest);
var challenge = $"BitcoinLab login {Guid.NewGuid()}";
var proof = key.SignBIP322(address, challenge, SignatureType.Simple);
```

The verifier needs only the address, the exact message and the signature.

```cs
Console.WriteLine(address.VerifyBIP322(challenge, proof)); // True
Console.WriteLine(address.VerifyBIP322(challenge + "!", proof)); // False
```

Even one extra character matters. For a login, the verifier would tie the challenge to the service and the session, expire it promptly and accept it only once. A fixed message could be copied and replayed.

### Did Nicolas sign the book’s message?

The original edition included a signature for the [book funding address](../introduction/crowdfunding_this_book.md). It uses the older Bitcoin signed-message format, which NBitcoin can also verify. Try it with the original text.

```cs
var book = BitcoinAddress.Create("1KF8kUVHK42XzgcmJF4Lxz4wcL5WDL97PB", Network.Main);
var message = "Nicolas Dorier Book Funding Address";
var signature = "H1jiXPzun3rXi0N9v9R5fAWrfEae9WPmlL5DJBj1eTStSvpKdRR8Io6/uT9tGH/3OnzG6ym5yytuWoA9ahkC3dQ=";
Console.WriteLine(book.VerifyBIP322(message, signature)); // True
```

> **Exercise** Change the capitalization of one word and run the check again. What does the original signature tell you about who controls that address *today*?

<!-- navigation -->

---

[← Previous](spend_your_coin.md) · [Contents](../SUMMARY.md) · [Next →](../key_generation/README.md)
