## Like the good ol’ days

If you put one address on every invoice, anyone who knows it can look up the payments it receives. A wallet can give each customer a fresh address instead.

```cs
using NBitcoin;

var first = new Key();
var second = new Key();
Console.WriteLine(first.PubKey == second.PubKey); // False
```

That was easy. Now try running a shop this way.

- Yesterday’s backup contains the first key. How will you recover a payment made to the second?
- The web server needs to put addresses on invoices. Does it really need the ability to spend the money too?

If you’re developing a web wallet and generate keys on behalf of your users, and one user gets hacked, they’ll immediately start suspecting you.

We’ll look at an early solution for delegating address creation, then tackle both questions with a [hierarchical deterministic wallet](bip_32.md).

<!-- navigation -->

---

[← Previous](is_it_random_enough.md) · [Contents](../SUMMARY.md) · [Next →](bip_38.md)
