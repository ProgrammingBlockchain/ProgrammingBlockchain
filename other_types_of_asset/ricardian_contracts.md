## Ricardian contracts

This example comes from Nicolas Dorier’s original article for the Coinprism blog. It explores a way to tie an Open Assets token to the terms promised by its issuer.

Imagine buying a token that lets you vote in an election. The issuer’s website lists three candidates, A, B and C. You come back tomorrow and discover that someone has replaced C with D. Which list did you agree to?

### Connect the terms to the asset

[Ian Grigg’s description of a Ricardian contract](https://iang.org/papers/ricardian_contract.html) brings together a human-readable agreement, data that software can interpret, a digital signature and an identifier for the document.

In [Open Assets](https://github.com/OpenAssets/open-assets-protocol/blob/master/specification.mediawiki), the asset ID depends on the script of the output used for issuance. We could use a [P2SH](../other_types_of_ownership/p2sh_pay_to_script_hash.md) output and include a commitment to the contract in the redeem script.

```text
RedeemScript = <HASH160(contract)> OP_DROP <issuer's spending script>
ScriptPubKey = OP_HASH160 <HASH160(RedeemScript)> OP_EQUAL
AssetId      = HASH160(ScriptPubKey)
```

The first instruction pushes the contract hash. `OP_DROP` removes it from the stack before the issuer’s spending script runs. It still forms part of the redeem script, so changing the contract changes the script hash the wallet expects.

### How does a wallet find the contract?

The issuer could put a URL in the marker metadata. The [asset definition file](https://github.com/OpenAssets/open-assets-protocol/blob/master/asset-definition-protocol.mediawiki) at that URL could include the voting rules and a link to a readable copy. This simplified example uses placeholders for the script and document hash.

```json
{
  "name": "Board election",
  "issuer_script": "<issuer script>",
  "contract_url": "https://issuer.example/election/terms",
  "contract_hash": "<hash of the human-readable terms>",
  "candidates": ["A", "B", "C"],
  "deadline": "2015-01-10"
}
```

Suppose we commit to the exact bytes of this file. Holders can save it, check the linked document against its hash and reconstruct the expected asset ID. Even a change in whitespace can matter, so agree on the encoding and keep the original bytes.

### What can we check?

- **Content.** Does the saved file match the commitment behind the asset ID?
- **Authority.** Does the issuer’s signature check out against a key the voter recognizes?
- **Availability.** If the website disappears, did the voter keep a copy of both the definition and the terms?

A hash can help a voter detect a changed list of candidates. It can’t make the issuer hold the election or count the votes honestly. Let’s see how we might represent the votes themselves.

<!-- navigation -->

---

[← Previous](unit_tests.md) · [Contents](../SUMMARY.md) · [Next →](liquid_democracy.md)
