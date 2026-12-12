# Neptune Plugins · 从时间线提取复核线索

[Neptune](https://github.com/Ryuchen/Neptune) 将本仓库挂载到 `modules/plugins/`。Python 3.11+ 下的 `summarize(sample, analysis)` 只调用已明确登记的本地函数，返回目标统计和复核提示。

## 怎样阅读一次汇总

| 字段 | 生成位置 | 解释 |
| --- | --- | --- |
| `top_targets` | [formatlogs](formatlogs/) | 按事件类型和目标分组，最多展示十项 |
| `notes` | [signatures](signatures/) | 提醒检查空文件、文件头与后缀差异、缺少日志或目标字段等情况 |

主仓库样例里，编辑器两次写入 `Note.txt`。它在统计表中只有一行，计数为 2。若要知道哪一次发生在 DNS 查询之前，需回到 `analysis.timeline`。空的 `notes` 只表示已有检查没有提出复核项。

## 修改汇总逻辑

保留同一目标重复出现、同名目标分属不同类型、完全没有事件三组样例。比较计数和提示，确保汇总不改变原始时间线。在主仓库执行 `python3 -m unittest discover -s tests -v`，连同报告渲染一起验证。
