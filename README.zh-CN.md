# cli-help-token-budget-compressor-20260724

Convert verbose CLI --help output into compact agent tool cards with token estimates and high-risk flag detection.

## 解决的痛点
Agents waste context reading huge help pages; developers need compact, safe summaries.

## 为什么现在值得做
The MCP vs CLI interface debate highlights CLIs as a practical agent surface, making concise help contracts timely.

## 安装与运行
需要 Python 3.11+，无第三方依赖。

```bash
python -m unittest
python main.py examples/input.txt
```

## 示例
请查看 `examples/`。输出通常为 JSON 或 CSV 风格终端结果，包含决策、评分或风险发现。

## 路线图
- 支持更多输入格式。
- 输出 GitHub Actions 注解。
- 增加 SARIF/Markdown 报告。
- 打包为可通过 pipx 安装的 CLI。

## 许可证
MIT
