## HD wallets (BIP 32)

Imagine you’re running that shop. Every order needs a new address, yesterday’s backup has to work tomorrow, and the web server has no business spending your money.

A [hierarchical deterministic wallet](https://bips.dev/32/) gives us a way to do all three. Let’s take those two long words one at a time.

### Deterministic

Given the same starting key and the same sequence of choices, we’ll get exactly the same keys again. Let’s generate five receiving addresses.

```cs
using NBitcoin;

var masterKey = new ExtKey();
var network = Network.RegTest;
for (uint i = 0; i < 5; i++)
{
    var child = masterKey.Derive(i);
    Console.WriteLine(child.PrivateKey.GetAddress(ScriptPubKeyType.Segwit, network));
}
```

An **extended private key** (`ExtKey`) contains a private key and a chain code, along with information about where it sits in the tree.

![An extended private key contains a key and a chain code](../assets/ExtKey.png)

Try the loop twice with the same `masterKey`. You’ll get the same five addresses. Restart the program and `new ExtKey()` will create a new root, so all five addresses change.

A wallet backup needs enough information to reproduce the same tree and recognize its payments. Keep track of the derivation paths, address types and any passphrase your wallet uses. Back up wallet metadata such as labels separately.

### Let the shop generate addresses

NBitcoin calls the public counterpart an **extended public key** (`ExtPubKey`). The rather memorable name for removing the private part is `Neuter()`.

![An extended public key contains a public key and a chain code](../assets/ExtPubKey.png)

```cs
ExtPubKey shop = masterKey.Neuter();
var onServer = shop.Derive(1).PubKey;
var inWallet = masterKey.Derive(1).PrivateKey.PubKey;
Console.WriteLine(onServer == inWallet); // True
```

The web server can issue an invoice using `onServer`. The wallet can find the corresponding private key offline. An extended public key reveals a whole branch of addresses, so give the shop only the branch it needs.

### Hierarchical

A key can have children and those children can have children of their own. The route from one key to another is a **derivation path**.

![Deriving a child by index](../assets/Derive1.png)

![Deriving a grandchild](../assets/Derive2.png)

Let’s take the second child of the second child. Remember, indices start at zero.

```cs
var stepByStep = masterKey.Derive(1).Derive(1);
var byPath = masterKey.Derive(new KeyPath("1/1"));
Console.WriteLine(stepByStep.Neuter() == byPath.Neuter()); // True
```

![A KeyPath combines the two derivation steps](../assets/DeriveKeyPath.png)

### Separate the departments

Suppose you’re the CEO. Accounting and Marketing each need a branch of the wallet. You want to keep the departments separate and let Accounting issue invoices.

![Accounting and Marketing have separate branches](../assets/CeoMarketingAccounting.png)

Remember how [nopara73 fixed a bunch of typos and left just as many](../second_communitry_edition.md)? Look at the numbers under Marketing and Accounting. We gave them both `0`. Let’s give Accounting its own branch, `1'`, before we send out any invoices.

Use a **hardened** step at the department boundary. A hardened step requires the parent’s extended private key. In a path, an apostrophe marks that step. Keep the private hierarchy offline and share only the department’s extended public key with its invoicing server.

```cs
var accounting = masterKey.Derive(1, hardened: true);
var invoices = accounting.Neuter();
var order = invoices.Derive(new KeyPath("5/50"));
var paymentKey = masterKey.Derive(new KeyPath("1'/5/50"));
Console.WriteLine(order.PubKey == paymentKey.PrivateKey.PubKey); // True
```

In this toy scheme, `1'` means Accounting, `5` is a customer and `50` is a payment. The two steps below Accounting are ordinary, non-hardened steps, so the invoicing server can derive them. See [BIP 44](https://bips.dev/44/) for a standard way of organizing wallet accounts.

> **Exercise** Generate an address for payment 51 on both sides. What information does the server need to keep so it doesn’t issue the same address twice?

<!-- navigation -->

---

[← Previous](bip_38.md) · [Contents](../SUMMARY.md) · [Next →](bip_39.md)
