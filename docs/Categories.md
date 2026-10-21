# 分类配置

分类名称、筛选选项和排行榜统计字段统一定义在 `browser/categories.py`。新增分类后，运行：

```sh
python3 export/generate_reporting_views.py
```

生成的 `export/reporting_views.sql` 随代码提交，CI 用 `--check` 检查它是否与定义一致。快照轮换和同机同步脚本继续读取这份 SQL。

`jumpscare` 显示为“惊吓片段”，统计列为 `categorySumJumpscare`。旧分类统计数组的位置保持不变，新分类追加在末尾。统计接口同时返回 `categoryIds`，供网站按 ID 匹配分类；原有 `categoryStats` 数组继续保留。

部署分类统计变更时，先按现有报告库快照流程使用新版 SQL 重建 `topUser` 视图，再让新版 browser 查询该视图。只更新 Python 分类定义不会给已有物化视图增加统计列。
