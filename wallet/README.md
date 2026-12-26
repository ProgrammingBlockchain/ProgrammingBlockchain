# Create your own wallet

Creating a wallet is incredibly tricky. We’ve already generated addresses and signed transactions. The next question is how to find the right coins in the first place.

Suppose your shop gets paid while your laptop is off. When you open it tomorrow, the wallet has to find that payment, check that it’s still there and work out whether it’s safe to spend.

| Approach | Who checks the rules? | Where does the wallet find payments? |
| --- | --- | --- |
| [Full node](full-node.md) | Your node | Locally validated blocks |
| [Pruned node](pruned-node.md) | Your node | Locally validated blocks, with limited history on disk |
| [Full-block SPV](full-spv-node.md) | Your client checks headers and inclusion | Whole blocks since the wallet was created |
| [Lightweight SPV](spv-node.md) | Your client checks headers and inclusion | Selected blocks or transaction proofs |
| [Web API](web-api.md) | Depends on the server and what you verify | An index run by you or a third party |

Whatever you choose, your wallet still needs to handle change addresses, pending transactions, conflicts, fees and reorganizations. It also needs to keep signing keys separate from services that only need to watch for payments.

<!-- navigation -->

---

[← Previous](../other_types_of_asset/proof_of_burn_and_reputation.md) · [Contents](../SUMMARY.md) · [Next →](full-node.md)
