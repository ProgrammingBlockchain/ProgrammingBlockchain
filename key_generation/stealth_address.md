## Stealth addresses in Dark Wallet

> **Historical example** The Dark Wallet types below are absent from NBitcoin 10.0.26. Read the code as an illustration of the design.

What if you wanted to publish just one donation address but receive each payment at a different destination? Dark Wallet’s **stealth addresses** were an early attempt at this. The payer could generate a fresh destination for the receiver without asking a server for a new address every time.

In Dark Wallet terminology, here are the different actors:

*   The **Payer** knows the **StealthAddress** of the **Receiver**.
*   The **Receiver** knows the **Spend Key**, a secret that will allow him to spend the coins he receives from such a transaction.
*   **Scanner** knows the **Scan Key**, a secret that allows him to detect the transactions that belong to the **Receiver**.

The rest is operational details. Underneath, this **StealthAddress** is composed of one or several **Spend PubKey**s (for multi sig), and one **Scan PubKey**.

![Public scan and spending keys form the stealth address](../assets/StealthAddress.png)

```cs
var scanKey = new Key();
var spendKey = new Key();
BitcoinStealthAddress stealthAddress
    = new BitcoinStealthAddress
        (
        scanKey: scanKey.PubKey,
        pubKeys: new[] { spendKey.PubKey },
        signatureCount: 1,
        bitfield: null,
        network: Network.Main);
```

The **payer** uses the stealth address and a temporary key (the **ephemeral key**) to generate a fresh public key for this payment. Both wallets must understand the stealth address format.

![The payer derives a destination using an ephemeral key](../assets/EphemKey.png)

Then, they will package the **Ephem PubKey** in a **Stealth Metadata** object embedded in the OP_RETURN of the transaction (as we did for the first challenge)

They will also add the output to the generated bitcoin address. (the address of the **Stealth pub key**)

![An OP_RETURN output carries the ephemeral public key](../assets/StealthMetadata.png)

```cs
var ephemKey = new Key();
Transaction transaction = Network.Main.CreateTransaction();
stealthAddress.SendTo(transaction, Money.Coins(1.0m), ephemKey);
Console.WriteLine(transaction);
```

The creation of the **EphemKey** is an implementation detail and you can omit it as NBitcoin will generate one automatically:

```cs
transaction = Network.Main.CreateTransaction();
stealthAddress.SendTo(transaction, Money.Coins(1.0m));
Console.WriteLine(transaction);
```

```json
{
  "hash": "7772b0ad19acd1bd2b0330238a898fe021486315bd1e15f4154cd3931a4940f9",
  "ver": 1,
  "vin_sz": 0,
  "vout_sz": 2,
  "lock_time": 0,
  "size": 93,
  "in": [],
  "out": [
    {
      "value": "0.00000000",
      "scriptPubKey": "OP_RETURN 060000000002b9266f15e8c6598e7f25d3262969a774df32b9b0b50fea44fc8d914c68176f3e"
    },
    {
      "value": "1.00000000",
      "scriptPubKey": "OP_DUP OP_HASH16051f68af989f5bf24259c519829f46c7f2935b756 OP_EQUALVERIFY OP_CHECKSIG"
    }
  ]
}
```

Then the payer adds and signs the inputs, then sends the transaction on the network.

The **Scanner** knowing the **StealthAddress** and the **Scan Key** can recover the **Stealth PubKey** and the expected **BitcoinAddress** payment.

![The scanner checks outputs for a matching payment](../assets/ScannerRecover.png)

Then the scanner checks if one of the outputs of the transaction corresponds to that address. If it does, then **Scanner** notifies the **Receiver** about the transaction.

The **Receiver** can then get the private key of the address with their **Spend Key**.

![The receiver uses the spending key to access the payment](../assets/ReceiverStealth.png)

The scan key let a service watch for payments while the receiver kept the spending key offline.

It should be noted that a **StealthAddress** can have multiple **spend pubkeys**, in which case, the address represents a multi sig.

The payer still knows which destination they used. Later spending patterns can reveal connections between payments, too. The point of the design was to avoid repeating the same destination for every payment.

<!-- navigation -->

---

[← Previous](bip_39.md) · [Contents](../SUMMARY.md) · [Next →](../other_types_of_ownership/README.md)
