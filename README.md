# cli-help-token-budget-compressor-20260724

Convert verbose CLI --help output into compact agent tool cards with token estimates and high-risk flag detection.

## Pain point
Agents waste context reading huge help pages; developers need compact, safe summaries.

## Why now
The MCP vs CLI interface debate highlights CLIs as a practical agent surface, making concise help contracts timely.

## Install and run
Requires Python 3.11+ and no third-party dependencies.

```bash
python -m unittest
python main.py examples/input.txt
```

## Example
See `examples/`. Typical output is JSON or CSV-style terminal output with decisions, scores, or findings.

## Roadmap
- Add richer input formats.
- Emit GitHub Actions annotations.
- Add SARIF/Markdown report output.
- Package as a pipx-installable CLI.

## License
MIT
