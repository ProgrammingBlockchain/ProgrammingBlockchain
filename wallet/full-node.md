## Full node

A full node checks that the blocks and transactions it accepts obey Bitcoin’s rules. If you run your own node, you can ask it about payments without handing a list of your addresses to someone else.

![A wallet can ask Bitcoin Core directly or use the web API of a block explorer that indexes a node.](../assets/WalletQueries.svg)

[Bitcoin Core](https://bitcoincore.org/en/download/) downloads and checks the blockchain during **initial block download** (IBD). Plan for bandwidth, CPU time and storage. A [pruned node](pruned-node.md) can cut the storage requirement.

### Ask your node how far it’s got

This optional example needs Bitcoin Core running locally on **regtest** with RPC enabled. If you don’t run a node, leave out the `--node` argument. You can follow the rest of the chapter without one.

```cs
using NBitcoin;
using NBitcoin.RPC;

if (args is ["--node", var cookiePath])
{
    var client = new RPCClient($"cookiefile={cookiePath}", "127.0.0.1:18443", Network.RegTest);
    var info = await client.GetBlockchainInfoAsync();
    Console.WriteLine($"Blocks {info.Blocks}, headers {info.Headers}");
    Console.WriteLine($"Initial block download {info.InitialBlockDownload}");
    Console.WriteLine($"Pruned {info.Pruned}");
}
else
{
    Console.WriteLine(Network.RegTest.GetGenesis().GetHash());
}
```

With your local regtest node running on its default RPC port, run `dotnet run -- --node "/path/to/regtest/.cookie"`. Substitute the path to the node’s authentication cookie file. Keep its contents private. This calls [getblockchaininfo](https://bitcoincore.org/en/doc/30.0.0/rpc/blockchain/getblockchaininfo/). It reads the node’s state without creating a wallet or making a payment. A regtest node has its own local chain, so don’t expect the block height to match mainnet.

A node can know every block and still have no idea which outputs are yours. You can load a wallet in Bitcoin Core, track scripts in your own application or use an [indexing service](web-api.md). Keep [RPC access](https://github.com/bitcoin/bitcoin/blob/master/doc/JSON-RPC-interface.md) private.

<!-- navigation -->

---

[← Previous](README.md) · [Contents](../SUMMARY.md) · [Next →](pruned-node.md)
