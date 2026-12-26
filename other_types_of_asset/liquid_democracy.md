## Liquid democracy

Imagine a company where the shareholders vote on business decisions. Alice knows marketing. When a proposal concerns finance, she’d like to hand her vote to Bob. Can we represent that choice with colored coins?

We need two kinds of assets. A **Power Coin** represents an ongoing right to vote. A **Voting Coin** represents a ballot for one particular question. Alice can lend Bob her vote today without giving him a say in every future decision.

### Issuing voting power

The founder (let’s call him Boss) issues Power Coins. In our diagrams they’re purple.

![Power Coins represent voting power](../assets/PowerCoin.png)

Let’s say three people are interested, Satoshi, Alice and Bob. (Yes, them again.)

Alice buys two Power Coins. She keeps one and transfers the other to Satoshi.

![Alice receives two Power Coins](../assets/Power2Alice.png)

![Alice transfers one Power Coin to Satoshi](../assets/PowerCoin2.png)

We’ll start from that ownership snapshot and simulate a single vote locally. Go back to [Unit tests](unit_tests.md) if you want to model how the Power Coins changed hands.

### Running a vote

Boss wants to borrow money to buy new production machinery. He issues a new asset for this proposal. Alice and Satoshi each receive one ballot.

![One Voting Coin each for Alice and Satoshi](../assets/PowerCoin3.png)

```cs
using NBitcoin;
using NBitcoin.OpenAsset;

var network = Network.RegTest;
var alice = new Key();
var bob = new Key();
var satoshi = new Key();
var boss = new Key();
var funding = network.CreateTransaction();
funding.Inputs.Add(new TxIn());
funding.Outputs.Add(Money.Coins(1m), boss.PubKey.Hash);

var repo = new NoSqlColoredTransactionRepository();
repo.Transactions.Put(funding);
var issuance = new IssuanceCoin(funding.Outputs.AsCoins().Single());
var oneVote = new AssetMoney(issuance.AssetId, 1);

var ballots = network.CreateTransactionBuilder()
    .AddCoins(issuance)
    .AddKeys(boss)
    .IssueAsset(alice.PubKey.Hash, oneVote)
    .IssueAsset(satoshi.PubKey.Hash, oneVote)
    .SetChange(boss.PubKey.Hash)
    .BuildTransaction(true);
repo.Transactions.Put(ballots);
```

### Delegating a ballot

Alice trusts Bob’s judgment on finance, so she transfers her Voting Coin to him. For clarity, we’ll leave fees out of this simulation.

![Alice delegates her ballot to Bob](../assets/PowerCoin4.png)

```cs
var aliceVote = ColoredCoin.Find(ballots, repo)
    .Single(c => c.ScriptPubKey == alice.PubKey.Hash.ScriptPubKey);
var delegation = network.CreateTransactionBuilder()
    .AddCoins(aliceVote)
    .AddKeys(alice)
    .SendAsset(bob.PubKey.Hash, oneVote)
    .BuildTransaction(true);
repo.Transactions.Put(delegation);
```

### Casting a vote

Boss announces separate destinations for yes and no. Satoshi is too busy to vote. Bob votes yes. Notice where we look up Bob’s coin. He received it in the **delegation**, after the initial distribution.

![Bob sends the delegated Voting Coin to the yes destination](../assets/PowerCoin5.png)

```cs
var yes = new Key().PubKey.Hash;
var bobVote = ColoredCoin.Find(delegation, repo).Single();
var vote = network.CreateTransactionBuilder()
    .AddCoins(bobVote)
    .AddKeys(bob)
    .SendAsset(yes, oneVote)
    .BuildTransaction(true);

var cast = ColoredCoin.Find(vote, repo).Single();
Console.WriteLine(cast.ScriptPubKey == yes.ScriptPubKey); // True
Console.WriteLine(cast.Amount == oneVote); // True
```

The tally is one yes, zero no and one uncast ballot. The board still has to decide whether that’s enough votes to approve the loan.

### What can go wrong?

A voter needs to know the proposal, the deadline and which destination means yes. An [asset definition](https://github.com/OpenAssets/open-assets-protocol/blob/master/asset-definition-protocol.mediawiki) can describe those rules. A [Ricardian contract](ricardian_contracts.md) can bind the published terms to the asset.

That leaves other questions. How do voters verify the original allocation? What if the same ballot moves again after it reaches a counting address? Could someone identify Alice by following her past votes? A public history makes some questions easier to check and some kinds of privacy harder to keep.

> **Exercise** Look up Satoshi’s ballot in `ballots` and have him vote no. Which transactions would you need to inspect to count both votes?

<!-- navigation -->

---

[← Previous](ricardian_contracts.md) · [Contents](../SUMMARY.md) · [Next →](proof_of_burn_and_reputation.md)
