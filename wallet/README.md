# Create your own wallet

Creating a wallet in Bitcoin is incredibly tricky. Let’s see how much of the job we’ve done already.

1. Generate addresses.
2. Recognize transactions paying those addresses.
3. Detect transactions spending those coins.
4. Show the history of the transactions involving this wallet.
5. Handle reorganizations.
6. Handle conflicts.
7. Calculate transaction fees.
8. Build and sign transactions.
9. Broadcast transactions.

Doing all of this by yourself from scratch requires serious skills and experience. Luckily there are tools you can use.

Suppose your shop gets paid while your laptop is off. When you open it tomorrow, the wallet has to find that payment, check that it’s still there and work out whether it’s safe to spend.

| Approach | Who checks the rules? | Where does the wallet find payments? |
| --- | --- | --- |
| [Full node](full-node.md) | Your node | Locally validated blocks |
| [Pruned node](pruned-node.md) | Your node | Locally validated blocks, with limited history on disk |
| [Full-block SPV](full-spv-node.md) | Your client checks headers and inclusion | Whole blocks since the wallet was created |
| [Lightweight SPV](spv-node.md) | Your client checks headers and inclusion | Selected blocks or transaction proofs |
| [Web API](web-api.md) | Depends on the server and what you verify | An index run by you or a third party |

Whatever you choose, keep signing keys separate from services that only need to watch for payments.

<!-- navigation -->

---

[← Previous](../other_types_of_asset/proof_of_burn_and_reputation.md) · [Contents](../SUMMARY.md) · [Next →](full-node.md)
