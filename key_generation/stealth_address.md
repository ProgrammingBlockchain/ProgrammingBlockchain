## Stealth addresses in Dark Wallet

> **Historical example** We tested these snippets with NBitcoin 5.0.83 in a separate console project. NBitcoin 10.0.26 no longer includes the Dark Wallet API.

What if you wanted to publish just one donation address but receive each payment at a different destination? Dark Wallet’s **stealth addresses** were an early attempt at this. The payer could generate a fresh destination for the receiver without asking a server for a new address every time.

In Dark Wallet terminology, here are the different actors:

*   The **Payer** knows the `stealthAddress` of the **Receiver**.
*   The **Receiver** knows the **Spend Key**, a secret that will allow him to spend the coins he receives from such a transaction.
*   **Scanner** knows the **Scan Key**, a secret that allows him to detect the transactions that belong to the **Receiver**.

The rest is operational details. Underneath, this `stealthAddress` is composed of one or several **Spend PubKey**s (for multi sig), and one **Scan PubKey**.

![Public scan and spending keys form the stealth address](../assets/StealthAddress.png)

```cs
using NBitcoin;
using NBitcoin.Stealth;

var scanKey = new Key();
var spendKey = new Key();
var stealthAddress = new BitcoinStealthAddress(
    scanKey: scanKey.PubKey,
    pubKeys: new[] { spendKey.PubKey },
    signatureCount: 1,
    bitfield: null,
    network: Network.Main);
```

The **payer** uses the stealth address and a temporary key (the **ephemeral key**) to generate a fresh public key for this payment. Both wallets must understand the stealth address format.

![The payer derives a destination using an ephemeral key](../assets/EphemKey.png)

Then, they will package the **Ephem PubKey** in a **Stealth Metadata** object embedded in the `OP_RETURN` of the transaction (as we did for the first challenge)

They will also add the output to the generated bitcoin address. (the address of the **Stealth pub key**)

![An OP_RETURN output carries the ephemeral public key](../assets/StealthMetadata.png)

You can try either example below with the `stealthAddress` we just created. In the first, we supply the ephemeral key ourselves.

```cs
var ephemKey = new Key();
var txWithSuppliedKey = Network.Main.CreateTransaction();
stealthAddress.SendTo(txWithSuppliedKey, Money.Coins(1.0m), ephemKey);
Console.WriteLine(txWithSuppliedKey);
```

Or we can leave out `ephemKey` and let NBitcoin generate one for us.

```cs
var txWithGeneratedKey = Network.Main.CreateTransaction();
stealthAddress.SendTo(txWithGeneratedKey, Money.Coins(1.0m));
Console.WriteLine(txWithGeneratedKey);
```

Here’s one run. Look for the two outputs under `out`.

```json
{
  "hash": "be9d4da49c5494d82ba2ee66184166fee7e6e5adb42b54da1758cf0b64c96452",
  "ver": 1,
  "vin_sz": 0,
  "vout_sz": 2,
  "lock_time": 0,
  "size": 93,
  "in": [],
  "out": [
    {
      "value": "0.00000000",
      "scriptPubKey": "OP_RETURN 060000000003cac22f0cf2214463993835df3cfd33c1b5463d9fda0dc5050e17c40083e80f0b"
    },
    {
      "value": "1.00000000",
      "scriptPubKey": "OP_DUP OP_HASH160 16bd7f094841cbb12899fdce06cf9b21e477c04b OP_EQUALVERIFY OP_CHECKSIG"
    }
  ]
}
```

Notice that `in` is still empty. The payer would add and sign the inputs before broadcasting the transaction.

The **Scanner** knowing the `stealthAddress` and the **Scan Key** can recover the **Stealth PubKey** and the expected `BitcoinAddress` payment.

![The scanner checks outputs for a matching payment](../assets/ScannerRecover.png)

Then the scanner checks if one of the outputs of the transaction corresponds to that address. If it does, then **Scanner** notifies the **Receiver** about the transaction.

The **Receiver** can then get the private key of the address with their **Spend Key**.

![The receiver uses the spending key to access the payment](../assets/ReceiverStealth.png)

The scan key let a service watch for payments while the receiver kept the spending key offline.

It should be noted that a `stealthAddress` can have multiple **spend pubkeys**, in which case, the address represents a multi sig.

The payer still knows which destination they used. Later spending patterns can reveal connections between payments, too. The point of the design was to avoid repeating the same destination for every payment.

<!-- navigation -->

---

[← Previous](bip_39.md) · [Contents](../SUMMARY.md) · [Next →](../other_types_of_ownership/README.md)
