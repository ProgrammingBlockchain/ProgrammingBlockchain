## Colored coins

Suppose a coffee shop sells vouchers for ten cups of coffee. The shop can give each customer a paper card and punch a hole in it for every cup. Or it can issue a digital token that the customer hands back one unit at a time.

A **colored coin** is a bitcoin output that carries an extra meaning for wallets that understand a particular protocol. In this chapter we’ll use [Open Assets](https://github.com/OpenAssets/open-assets-protocol/blob/master/specification.mediawiki), created by Flavien Charlon.

![A colored coin combines an asset ID and quantity with a bitcoin output](../assets/ColoredCoin.png)

A regular Bitcoin wallet sees an output worth a small number of satoshis. An Open Assets wallet can also tell that the output represents, say, ten coffee vouchers. It does that by interpreting a marker in the transaction and following the history of the coins.

The same Bitcoin scripts and signatures control who can spend the output. The extra rules determine what happens to the vouchers. And you still have to trust the shop to make the coffee.

We’ll use the same idea for a book token and for a vote. Then we’ll see how to tie the issuer’s promises to an asset using a [Ricardian contract](ricardian_contracts.md).

<!-- navigation -->

---

[← Previous](README.md) · [Contents](../SUMMARY.md) · [Next →](issuing_an_asset.md)
