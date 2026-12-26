## Simplified payment verification

Suppose a server tells your wallet, “Your payment is in block 500.” How can you check that without taking the server’s word for it?

A **Simplified Payment Verification** (SPV) client follows block headers, checking their links and proof of work. Each header contains a **Merkle root** that commits to an ordered list of transaction IDs.

### Four transactions, one root

Imagine a block with four transaction IDs, A through D. Each pair is hashed together. The pair of results is hashed again to produce the root.

```text
             Root
           /      \
        H(A,B)   H(C,D)
        /   \     /   \
       A     B   C     D
```

If your payment is **C**, you need only **D**, **H(A,B)** and the left or right position of each sibling. Combine C with D, then combine that result with H(A,B) on the left. Compare the result with the root in the header you already checked. The missing siblings and their positions form a **Merkle proof**.

### Try it with NBitcoin

Let’s create the four leaves locally. We’re only testing inclusion, so our sample block needs neither valid funding transactions nor proof of work.

```cs
using NBitcoin;

var network = Network.RegTest;
var block = network.Consensus.ConsensusFactory.CreateBlock();
for (int i = 0; i < 4; i++)
{
    var tx = network.CreateTransaction();
    tx.Outputs.Add(Money.Satoshis(10_000 + i), new Key().PubKey.Hash);
    block.Transactions.Add(tx);
}
block.UpdateMerkleRoot();
var expectedRoot = block.Header.HashMerkleRoot;
var paymentId = block.Transactions[2].GetHash();
var proof = block.Filter(paymentId).PartialMerkleTree;
```

Check the root **and** the transaction ID. A valid proof for somebody else’s payment is of little use to you.

```cs
Console.WriteLine(proof.Check(expectedRoot)); // True
Console.WriteLine(proof.GetMatchedTransactions().Contains(paymentId)); // True
Console.WriteLine(proof.Check(uint256.Zero)); // False
```

In a real wallet you’d take the root from a header on the chain you follow, independently of the peer supplying the proof. Inclusion alone doesn’t establish that every transaction obeyed Bitcoin’s rules or that your output remains unspent.

### How does the wallet discover payments?

Early lightweight wallets sent [Bloom filters](https://bips.dev/37/) to peers to ask for matching transactions. These filters can [reveal which addresses belong together](https://jonasnick.github.io/blog/2015/02/12/privacy-in-bitcoinj/).

[Compact block filters](https://bips.dev/157/) reverse the direction. The wallet downloads a [filter for each block](https://bips.dev/158/), checks it locally and fetches blocks that might contain a payment. A peer can still learn from those block requests. [Neutrino](https://github.com/lightninglabs/neutrino) is an implementation of this approach.

> **Exercise** Request a proof for A instead of C, but keep checking for C. Which of the three results changes?

<!-- navigation -->

---

[← Previous](full-spv-node.md) · [Contents](../SUMMARY.md) · [Next →](web-api.md)
