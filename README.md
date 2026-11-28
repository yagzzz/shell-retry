# Shell Retry

Shell Retry suggests corrections to mistyped terminal commands. Use it interactively after a failed command, or give it captured error output to preview suggestions without replaying the command. It preserves the rule engine from [The Fuck](https://github.com/nvbn/thefuck) and runs on modern Python.

![Shell Retry preview showing git statsu corrected to git status](docs/screenshots/terminal.png)

## Installation

Use Python 3.10 or later. From a source checkout:

```sh
python -m pip install .
shell-retry --help
```

For an isolated global command, install the checkout with `pipx install .`. The original `thefuck` command and Python rule namespace are available for existing setups.

## Choose a workflow

| Workflow | Command | Behavior |
| --- | --- | --- |
| Preview from an error log | `shell-retry --preview error.txt -- "git statsu"` | Prints up to five suggestions from captured output. |
| Generate shell integration | `shell-retry --alias retry` | Prints the shell-specific alias definition. |
| Use the interactive alias | `retry` | Looks up the last command and presents suggested corrections. |

For Bash or Zsh, add the generated alias to your shell startup file:

```sh
eval "$(shell-retry --alias retry)"
```

For PowerShell, add `Invoke-Expression (shell-retry --alias retry | Out-String)` to your profile. Restart the terminal and run `retry` after a failure. The interactive workflow can replay the original command. Choose preview mode for commands with side effects you need to run only once.

## Rules and configuration

Rules match command text and output. Preview uses a UTF-8 file that you supply and prints suggestions to standard output. Keep error logs local if they contain credentials. Treat custom rules and settings as executable Python code from trusted sources.

See the [bundled rules](docs/rules.md) for supported corrections. The modernization addresses upstream startup failures caused by removed Python modules and outdated Windows console support. [Upstream compatibility issue](https://github.com/nvbn/thefuck/issues/1608)

## Development

```sh
python -m pip install . pytest pytest-mock pytest-benchmark mock
python -m pytest -q --ignore=tests/functional
```

The core rule engine is in `thefuck/`. The command entry points and preview tests live under `thefuck/entrypoints/` and `tests/entrypoints/`.

Shell Retry is an MIT-licensed derivative. [License and attribution](LICENSE.md)
