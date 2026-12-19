![Rray · C++ Systems · Agent Engineering](assets/banner.svg)

南京邮电大学 · 计算机科学与技术　 /　 [网站](https://rrrayy.github.io/)　 [文章](https://rrrayy.github.io/blog/)　 [CSDN](https://blog.csdn.net/rr666888)　 [邮箱](mailto:3111937934@qq.com)

## 开源贡献

| 上游项目 | 改动 | 状态 |
| --- | --- | --- |
| [nlohmann/json #6256](https://github.com/nlohmann/json/pull/6256) | 单操作 JSON Patch 使用 `string_view` 查找长键，避免临时分配 | [已获批准](https://github.com/nlohmann/json/pull/6256#pullrequestreview-6410522370) |
| [Apache Traffic Server #14232](https://github.com/apache/trafficserver/pull/14232) | 修正 `TSHttpSsnReenable` 的回调事件码 | 已合并 |
| [Apache Traffic Server #14230](https://github.com/apache/trafficserver/pull/14230) | 清除 `schedule_spawn` 返回事件上残留的分配标记 | 已合并 |

## [EvidenceOps](https://github.com/Rrrayy/EvidenceOps)　故障诊断工作台

我在做一个能复核诊断结论的 Agent。点开报告里的引用，可以看到这次运行采集的日志原文、版本和时间。即使日志已经轮转，也能回看当时的依据。

<picture>
	<source media="(prefers-color-scheme: dark)" srcset="assets/architecture-dark.svg">
	<img width="100%" src="assets/architecture-light.svg" alt="EvidenceOps 系统架构，LangGraph 调度受控工具，证据按运行归档并支撑诊断报告">
</picture>

LangGraph 编排单 Agent 的五个阶段，保留 Agent Loop 回退入口。系统检查引用是否属于本次运行，评审者逐条判断证据能否支持结论。

[架构与边界](https://github.com/Rrrayy/EvidenceOps/blob/main/docs/architecture-status.md)　 /　 [控制台 · Mock 演示](https://github.com/Rrrayy/EvidenceOps/blob/main/docs/assets/console-evidence-citation.png)　 /　 [人工评测](https://github.com/Rrrayy/EvidenceOps/blob/main/docs/evaluation-human-review-v1.md)

<details>
<summary>终端演示 · 查看日志解析器的运行入口</summary>

<!-- demo:start -->
[查看解析器运行示例](https://github.com/Rrrayy/EvidenceOps/blob/main/cpp/log_evidence_engine/README.md)
<!-- demo:end -->

</details>

## 成品演示

<table>
<tr><td width="50%"><b><a href="https://github.com/Rrrayy/2048">方格智算 · 2048</a></b><br><sub>C++20 · Qt 6 · Expectimax</sub></td><td width="50%"><b><a href="https://github.com/Rrrayy/job-desk">Job Desk · 求职工作台</a></b><br><sub>Node.js · CLI · MCP</sub></td></tr>
<tr><td><a href="https://github.com/Rrrayy/2048"><img width="100%" src="assets/demos/gameplay.gif" alt="AI 自动对局实录"></a></td><td><a href="https://github.com/Rrrayy/job-desk"><img width="100%" src="assets/demos/interview.png" alt="Job Desk 面试准备、题库与今日复习"></a></td></tr>
<tr><td valign="top">固定种子测试 10,000 局，97.61% 达到 2048，90.71% 达到 4096。<br><br><a href="https://github.com/Rrrayy/2048/blob/main/docs/BENCHMARK.md">实验数据 ↗</a></td><td valign="top">从岗位投递到面试复盘，把真实面试题整理进题库，按计划复习。<br><br><a href="https://github.com/Rrrayy/job-desk/releases/latest">下载 Windows 便携版 ↗</a></td></tr>
</table>

## 技术栈

![C++ · Python · Linux · Qt · FastAPI · Node.js · Next.js · PostgreSQL · Redis · Docker · CMake · GitHub Actions](https://skillicons.dev/icons?i=cpp,py,linux,qt,fastapi,nodejs,nextjs,postgres,redis,docker,cmake,githubactions&perline=12)

| 方向 | 技术 |
| --- | --- |
| 系统与网络 | C++17 / 20 · Linux · epoll · 多线程 · muduo · Protobuf · ZooKeeper |
| Agent 与后端 | Python · FastAPI · asyncio · Pydantic · LangGraph · SSE · MCP |
| 存储与检索 | SQLite · PostgreSQL · pgvector · MySQL · SQLAlchemy · Alembic · BM25 · RRF |
| 应用开发 | Qt 6 · Node.js · Next.js |
| 构建与验证 | CMake · GDB · Docker · CTest · pytest · GitHub Actions |

## GitHub 活跃度

<p align="center">
	<img width="48%" src="https://github-readme-stats.vercel.app/api?username=Rrrayy&show_icons=true&hide_border=true&theme=transparent&hide_rank=true" alt="GitHub 统计">
	<img width="49%" src="https://streak-stats.demolab.com/?user=Rrrayy&theme=transparent&hide_border=true" alt="连续贡献记录">
</p>

![近期活跃趋势](https://github-readme-activity-graph.vercel.app/graph?username=Rrrayy&theme=github-compact&bg_color=00000000&line=8578ed&point=24ab94&color=8796a9&hide_border=true&area=true)

<!-- extras:start -->
<!-- extras:end -->

<picture>
	<source media="(prefers-color-scheme: dark)" srcset="assets/maze-dark.svg">
	<img width="100%" src="assets/maze-light.svg" alt="像素小兽沿贡献日历收集光点">
</picture>
