# 陈方润 · Rray

**南京邮电大学 · 计算机科学与技术 · 本科（2028 届）**

**C++ 系统工程**　·　**Agent Harness**

[个人网站](https://rrrayy.github.io)　·　[技术文章](https://rrrayy.github.io/blog/)　·　[邮箱](mailto:3111937934@qq.com)

---

## 开源贡献

[apache/trafficserver](https://github.com/apache/trafficserver)（Apache 顶级项目）两个事件系统修复已合并进 v11.0.0：[#14230](https://github.com/apache/trafficserver/pull/14230)　·　[#14232](https://github.com/apache/trafficserver/pull/14232)

---

## 正在做的

### EvidenceOps　·　证据驱动的故障诊断 Agent

每次 Run 把模型调用、受限工具执行、运行证据与诊断报告绑在一起，支持历史回查与离线评测。

```mermaid
flowchart LR
    Request[请求] --> Run[Agent Run]
    Run --> Agent[Agent Loop / LangGraph]
    Agent --> Tools[受控只读工具]
    Tools --> Evidence[运行证据]
    Evidence --> Report[诊断报告]
    Report --> Review[规则检查与人工语义审核]
```

包含 C++20 日志解析、上下文与 Token 预算治理、BM25 / RRF 检索对照，以及 20 案例离线诊断评测。

[源码](https://github.com/Rrrayy/EvidenceOps)　·　[项目说明](https://rrrayy.github.io/projects/evidenceops/)

---

## 技术栈

**语言**
C++17 / C++20 · Python · SQL

**系统与网络**
Linux · TCP/IP · epoll · 多线程 · 内存管理

**框架与中间件**
muduo · Protobuf · ZooKeeper · FastAPI · asyncio · LangGraph · Pydantic

**数据与检索**
PostgreSQL · SQLite · MySQL · SQLAlchemy · Alembic · BM25 · RRF

**工具链**
CMake · GDB · Docker · pytest · Git · GitHub Actions

---

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)"
            srcset="https://raw.githubusercontent.com/Rrrayy/Rrrayy/gh-pages/github-contribution-grid-snake-dark.svg?v=6"/>
    <img alt="GitHub 贡献轨迹" width="900"
         src="https://raw.githubusercontent.com/Rrrayy/Rrrayy/gh-pages/github-contribution-grid-snake.svg?v=6"/>
  </picture>
</p>