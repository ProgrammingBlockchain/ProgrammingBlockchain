## Project setup

Open a terminal and run `dotnet --version`. With the [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) installed you should see `10.0.x`. If the command is missing, check that you installed the SDK and reopen the terminal.

### Create the console app

Run these commands in a folder where you keep your projects. They’re the same on Windows, macOS and Linux.

```sh
dotnet new console -n BitcoinLab -f net10.0
cd BitcoinLab
dotnet package add NBitcoin --version 10.0.26
```

[NBitcoin](https://github.com/MetacoSA/NBitcoin) is the Bitcoin library that Nicolas Dorier, one of the authors of this book, wrote in C#. We’ve pinned the [NuGet package](https://www.nuget.org/packages/NBitcoin/10.0.26) so you can run the examples with the version we used.

### Make your first address

Open `BitcoinLab` in your editor. Replace everything in `Program.cs` with the following code and save it.

```cs
using NBitcoin;

var key = new Key();
var address = key.PubKey.GetAddress(ScriptPubKeyType.Segwit, Network.RegTest);
Console.WriteLine(address);
```

From the directory containing `BitcoinLab.csproj`, run the app.

```sh
dotnet run
```

You should see an address beginning with `bcrt1q`. Run it again. The prefix stays the same, but the rest changes because `new Key()` generates a fresh private key each time. The program only prints the address.

`Network.RegTest` selects Bitcoin’s local testing network. Generating an address doesn’t contact a node or save the key. Keep these examples separate from any wallet you use.

### Following the code

Start each lesson with an empty `Program.cs`. Copy the first C# block, including the `using` lines, then append the other C# blocks in order. Run `dotnet run` after saving. Addresses and transaction IDs made with random keys will differ from the ones in the book.

<!-- navigation -->

---

[← Previous](pre-requisites.md) · [Contents](../SUMMARY.md) · [Next →](../bitcoin_transfer/README.md)
