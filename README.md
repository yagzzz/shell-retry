# Shell Retry

Shell Retry suggests corrections to failed terminal commands on Python 3.10 and newer. It is an independently maintained MIT-licensed fork of [The Fuck](https://github.com/nvbn/thefuck).

## Install

```sh
python -m pip install .
shell-retry --help
```

Run this from a checkout. For a global command with an isolated environment, use `pipx install .`.

## Preview a correction

Give Shell Retry a failed command and a file with its captured output. Preview mode displays up to five suggestions without replaying the original command or executing a suggestion.

```sh
shell-retry --preview error.txt -- "git statsu"
```

Keep error logs local if they contain credentials. Use a trusted rule configuration because rules are Python code.

## Use from your shell

For Bash or Zsh, put the following in your shell configuration:

```sh
eval "$(shell-retry --alias retry)"
```

For PowerShell, add `Invoke-Expression (shell-retry --alias retry | Out-String)` to your profile. Run `retry` after a failed command. The interactive alias uses the upstream replay-and-confirm workflow. Use preview mode for a command that should run only once.

## Changes from upstream

- Install with a current wheel builder and no build-time `pkg_resources`.
- Use supported Python APIs for executable lookup, custom rule loading and version reporting.
- Use Colorama's modern Windows console support.
- Inspect previously captured output without replaying the failed command.

See upstream reports [#1457](https://github.com/nvbn/thefuck/issues/1457), [#1449](https://github.com/nvbn/thefuck/issues/1449), [#1527](https://github.com/nvbn/thefuck/issues/1527), [#1444](https://github.com/nvbn/thefuck/issues/1444) and [#1608](https://github.com/nvbn/thefuck/issues/1608).

The original `thefuck` command and rule namespace remain available. See [LICENSE.md](LICENSE.md) for the original copyright and license.

See the [bundled rule reference](docs/rules.md) for the supported corrections.

Source baseline: [c7e7e1d884d3](https://github.com/nvbn/thefuck/commit/c7e7e1d884d3).
