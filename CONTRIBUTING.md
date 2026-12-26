# Contributing to the book

If you had to read a paragraph three times, the next reader probably will too. Tell us where you got stuck in [an issue](https://github.com/ProgrammingBlockchain/ProgrammingBlockchain/issues/new) or send a pull request.

For a typo, open the chapter on GitHub, choose the pencil icon, edit the Markdown and preview your change. GitHub can create a fork for you when you propose the edit.

For a longer change, clone your fork and open it in any text editor.

- Keep the example small enough to try in the [console project](introduction/project_setup.md). Run it in a fresh `Program.cs` and include the expected result. Never use wallet secrets or real funds.
- Put diagrams in `assets/` and use relative links with the exact filename, including capitalization.
- Add new chapters to [SUMMARY.md](SUMMARY.md) in reading order. Keep the chapter text above the `<!-- navigation -->` marker. The book tool manages the links below it.
- Open a pull request against `master`. Tell us what you changed and what you tried.

When reporting broken code, include the chapter, error message, .NET SDK version (`dotnet --version`) and NBitcoin version. Remove any private keys, recovery words and credentials before posting.

## Checking a change

From the repository root with Python 3.10 or later, run `python tools/book.py` to check local links and navigation. If your system calls Python `python3`, use that name instead.

After adding or moving a page, run `python tools/book.py --write`. Review the updated Markdown and include it in the pull request.

With the .NET 10 SDK installed, `python tools/check_examples.py` builds and runs the C# blocks from each lesson in a temporary console project. It compares printed numbers and booleans with the expected results in comments such as `// True`. The historical Dark Wallet listing is excluded. The optional Bitcoin Core example runs its offline branch. Review changes to the snippets before running them.

## Offline editions

Install [Pandoc 3](https://pandoc.org/installing.html) and Python 3.10 or later. From the repository root, run the following command.

```sh
python tools/book.py --build
```

Open `_book/ProgrammingBlockchain.html` in a browser or `_book/ProgrammingBlockchain.epub` in an ebook reader. Both include the diagrams. For a PDF, print the HTML from a Chromium browser, choose **Save as PDF** and turn off the browser’s own headers and footers. The print stylesheet adds page numbers and wraps long code lines.

Commit the Markdown and source files. The generated `_book` directory is ignored by Git.
