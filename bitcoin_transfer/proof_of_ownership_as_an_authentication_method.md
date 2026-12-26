## Proof of ownership as an authentication method

Suppose I send you a message saying “I am Satoshi Nakamoto.” I’ve even signed it with a Bitcoin private key.

Impressed?

You shouldn’t be. You can do it too.

What if I tell you, “That’s my address”? You can ask me to sign a message of *your* choosing and check it against that particular address. We won’t need to move a single coin.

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

Try replacing the challenge with `"I am Satoshi Nakamoto."` before you sign it. The first check still returns `True`. Was that so hard? All you’ve demonstrated is that you can sign for the address you just made.

Even one extra character matters. For a login, the verifier would tie the challenge to the service and the session, expire it promptly and accept it only once. A fixed message could be copied and replayed.

### Did Nicolas sign the book’s message?

> **Exercise** Verify that Nicolas sensei is not lying!

Remember the [address we gave you for buying us pizza](../introduction/crowdfunding_this_book.md)? Here’s a real signature from Nicolas for that address. He used the older Bitcoin signed-message format. NBitcoin can verify that too.

```cs
var book = BitcoinAddress.Create("1KF8kUVHK42XzgcmJF4Lxz4wcL5WDL97PB", Network.Main);
var message = "Nicolas Dorier Book Funding Address";
var signature = "H1jiXPzun3rXi0N9v9R5fAWrfEae9WPmlL5DJBj1eTStSvpKdRR8Io6/uT9tGH/3OnzG6ym5yytuWoA9ahkC3dQ=";
Console.WriteLine(book.VerifyBIP322(message, signature)); // True
```

Now change the capitalization of one word and run the check again. What does the original signature tell you about who controls that address *today*?

### Sidenote

Do you know how PGP works? Pretty similar, right?

Maybe this can be the foundation of a more user-friendly PGP alternative. Please build it on top of NBitcoin :-)

<!-- navigation -->

---

[← Previous](spend_your_coin.md) · [Contents](../SUMMARY.md) · [Next →](../key_generation/README.md)
