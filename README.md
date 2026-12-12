# Neptune-Plugins

[Neptune](https://github.com/Ryuchen/Neptune/tree/python3) 的 Python 3.11+ 报告插件。路径为 `modules/plugins/`。`summarize(sample, analysis)` 只调用显式注册的本地函数。

- `formatlogs.top_targets` 按事件类型和目标统计，最多展示十项。
- `signatures.review` 标注空文件、文件头与后缀不一致、缺少日志或目标字段等情况。

插件仅提供复核提示，不能判定样本是否恶意。用主仓库的 `python3 -m unittest discover -s tests` 验证与其他组件的接口。
