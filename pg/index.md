# PostgreSQL 源码学习 · Index

- season_id: 7003980
- total: 100
- url: https://space.bilibili.com/306901642/lists/7003980?type=season
- cover: `covers/{NNN}.jpg`
- SSOT: `titles.json`（本文件由 `generate.py` 生成）

## Modules

| module | key | count | pgnote | desc |
|---|---|---|---|---|
| 解析 | parser | 11 | backend/parser | 词法/语法/语义分析 |
| 优化 | optimizer | 17 | backend/optimizer | 查询规划、代价、Join、并行 |
| 执行 | executor | 9 | backend/executor | 执行器、表达式、TTS、ModifyTable 入口 |
| 访问 | access | 16 | backend/access/heap · nbtree · amroutine | 表/索引访问方法：heap DML、HOT/VACUUM、nbtree、AM |
| 存储 | storage | 6 | backend/storage/page · buffer | 页布局与缓冲池（不含锁；锁归控制） |
| 控制 | control | 23 | backend/access/transam · storage/lmgr | 事务/MVCC/可见性、锁、WAL 与恢复（pgnote 中跨 access/transam 与 storage/lmgr） |
| 其他 | other | 18 | meta · tcop · utils · node · tools · replication | Meta/Tcop 入门、Utils 内存、Node、Tools、Replication 概览、里程碑 |

## Videos

| # | module | bvid | title | cover |
|---|---|---|---|---|
| 001 | 其他 | BV1NkqUBzEA5 | PostgreSQL源码：编译、安装、连接、调试 | covers/001.jpg |
| 002 | 其他 | BV16sBMBQE6N | PostgreSQL源码：核心目录介绍 | covers/002.jpg |
| 003 | 其他 | BV1pMv4BvEJ5 | PostgreSQL源码：启动过程简单梳理 | covers/003.jpg |
| 004 | 其他 | BV1EYiuBEEQd | PostgreSQL源码：语句的执行阶段，核心函数 exec_simple_query | covers/004.jpg |
| 005 | 其他 | BV1eEibB8EKV | PostgreSQL源码：一条Select语句的完整执行流程 | covers/005.jpg |
| 006 | 解析 | BV1uqiyBYEpE | PostgreSQL源码：Select 语句的语法分析过程: 文本--->bison--->SelectStmt | covers/006.jpg |
| 007 | 解析 | BV1xzrTBNEm6 | PostgreSQL源码：Select 语句的语义分析过程Overview: SelectStmt--->Analyze--->Query | covers/007.jpg |
| 008 | 解析 | BV1gp69BBEQ9 | PostgreSQL源码：Select 语句的语义分析初探:｜PG逻辑结构和元数据表｜pgAdmin使用 | covers/008.jpg |
| 009 | 解析 | BV1h46dBCEaM | PostgreSQL源码：Select 语句的语义分析｜分析表名｜PG中关系的多种抽象 | covers/009.jpg |
| 010 | 解析 | BV1fCrvBNE6m | PostgreSQL源码：Select 语句的语义分析｜分析表名｜Schema从SQL到源码 | covers/010.jpg |
| 011 | 解析 | BV1aWrjBKEPb | PostgreSQL源码：Select 语句的语义分析｜分析表名｜从表名到Relation缓存 | covers/011.jpg |
| 012 | 解析 | BV1DfrWBsE6Y | PostgreSQL源码：Select 语句的语义分析｜再认识一下SysCache吧 | covers/012.jpg |
| 013 | 解析 | BV1FmkwB7ERT | PostgreSQL源码：Select 语句的语义分析｜表别名和名称空间 | covers/013.jpg |
| 014 | 解析 | BV1rXrCBcERe | PostgreSQL源码：Select 语句的语义分析｜PG如何构建数据源别名 | covers/014.jpg |
| 015 | 解析 | BV1sirUB7Ege | PostgreSQL源码：Select 语句的语义分析｜PG如何将输出列转为表达式 | covers/015.jpg |
| 016 | 解析 | BV1VyrQBzELm | PostgreSQL源码：Select 语句的语义分析｜Where条件｜PG如何处理表达式和操作符重载 | covers/016.jpg |
| 017 | 优化 | BV1CskxBnELe | PostgreSQL源码：Select 查询规划｜速览基于代价模型的路径规划 | covers/017.jpg |
| 018 | 优化 | BV1LbkMB9Esj | PostgreSQL源码：Select 查询规划｜速览PG查询规划核心函数｜创建PlannedStmt | covers/018.jpg |
| 019 | 执行 | BV1NRkgByE7j | PostgreSQL源码：Select 查询执行｜PG执行器获取数据流程概览 | covers/019.jpg |
| 020 | 存储 | BV18EkEB3Eam | PostgreSQL源码：存储引擎1｜Page页面布局概览 | covers/020.jpg |
| 021 | 存储 | BV1wVBfBAEU9 | PostgreSQL源码：存储引擎2｜PageInspector 读取页面和tuple属性值 | covers/021.jpg |
| 022 | 访问 | BV1YSBZBUEv4 | PostgreSQL源码：存储引擎3｜Insert ｜ PG数据插入底层原理 | covers/022.jpg |
| 023 | 访问 | BV1f6zCBHE2J | PostgreSQL源码：存储引擎4｜Insert ｜ PG数据插入延迟状态更新 | covers/023.jpg |
| 024 | 访问 | BV1a5zCBgEYS | PostgreSQL源码：存储引擎5｜Delete ｜ PG中的逻辑删除 | covers/024.jpg |
| 025 | 访问 | BV1iTz1BXEow | PostgreSQL源码：存储引擎5｜Delete ｜ PG中的逻辑删除2｜t_infomask2 | covers/025.jpg |
| 026 | 访问 | BV1VFzqBxEJK | PostgreSQL源码：存储引擎5｜Update ｜ PG中的更新｜HOT简介 | covers/026.jpg |
| 027 | 控制 | BV1fg6GBvEdZ | PostgreSQL源码：MVCC｜隔离级别的核心｜可见性判断 | covers/027.jpg |
| 028 | 执行 | BV1fBzXByEpQ | PostgreSQL源码：Executor｜Insert｜插入语句的执行流程 | covers/028.jpg |
| 029 | 控制 | BV1NbFTz2Erh | PostgreSQL源码：Transaction｜事务的四大特性及其主流实现方式｜ | covers/029.jpg |
| 030 | 控制 | BV1CCfDBwER8 | PostgreSQL源码：Transaction｜事务的隔离级别简介 & 什么是丢失更新？ | covers/030.jpg |
| 031 | 控制 | BV121cczeEjV | PostgreSQL源码：Transaction｜事务的持久性保证｜insert语句中的wal | covers/031.jpg |
| 032 | 控制 | BV16qFDzFEss | PostgreSQL源码：Transaction｜PG中预写日志和检查点如何用于数据库恢复 | covers/032.jpg |
| 033 | 控制 | BV1JWcqzxEqa | PostgreSQL源码：Transaction｜insert完整执行流程｜数据、日志、事务管理 | covers/033.jpg |
| 034 | 控制 | BV1qDADzwE6q | PostgreSQL源码：Transaction｜事务状态管理｜TBlockState和TransState | covers/034.jpg |
| 035 | 控制 | BV1WgPgzcExv | PostgreSQL源码：Transaction｜虚拟事务id｜LocalTransactionId｜时机、作用、区分xid | covers/035.jpg |
| 036 | 控制 | BV1FJAfzxEMY | PostgreSQL源码：Transaction｜物理事务id｜TransactionId｜时机、作用、回环问题 | covers/036.jpg |
| 037 | 控制 | BV16sPqzvE6m | PostgreSQL源码：Transaction｜PG源码全解析事务块管理过程｜BEGIN; INSERT; COMMIT; | covers/037.jpg |
| 038 | 控制 | BV1JAP1zXE5Z | PostgreSQL源码：Transaction｜MVCC多版本并发控制｜快照的作用｜快照隔离级别中的异常原因 | covers/038.jpg |
| 039 | 控制 | BV15JP4zFEtB | PostgreSQL源码：Transaction｜MVCC实现可重复读隔离级别｜写偏移异常解析 | covers/039.jpg |
| 040 | 控制 | BV1QnNMzzENj | PostgreSQL源码：Transaction｜MVCC实现可重复读隔离级别｜写偏移异常解析 | covers/040.jpg |
| 041 | 控制 | BV1VENgzUEbV | PostgreSQL源码：Transaction｜可重复读隔离级别异常｜只读事务异常 | covers/041.jpg |
| 042 | 控制 | BV13WcQzQEQT | PostgreSQL源码：Lock｜锁分类和冲突矩阵｜RowExclusiveLock | covers/042.jpg |
| 043 | 控制 | BV1gLAAzDEHb | PostgreSQL源码：Lock｜update 语句中的加锁/解锁流程｜pg_locks, vxid, RowExclusive | covers/043.jpg |
| 044 | 控制 | BV1EXAuzSE4b | PostgreSQL源码：Lock｜PG中锁的逻辑结构｜进程和锁的映射关系｜PROCLOCK | covers/044.jpg |
| 045 | 控制 | BV1MLXvByEFp | PostgreSQL源码：Lock｜PG 锁、冲突检测和阻塞控制｜LockCheckConflicts, ProcSleep | covers/045.jpg |
| 046 | 其他 | BV1vwD1BjEUX | PostgreSQL源码：MemoryContext｜内存上下文管理生命周期｜像管理文件一样优雅｜像喝水一样自然 | covers/046.jpg |
| 047 | 其他 | BV1VHD9BvEVm | PostgreSQL源码：MemoryContext｜内存管理双轨制｜内存上下文和数据缓冲区的区别 | covers/047.jpg |
| 048 | 其他 | BV1koQ3BeEbQ | PostgreSQL源码：MemoryContext｜顶级内存上下文和责任划分 | covers/048.jpg |
| 049 | 其他 | BV1HaQJB9E9A | PostgreSQL源码：MemoryContext｜执行期内存上下文管理｜Portal, Query, Expr, Transaction | covers/049.jpg |
| 050 | 其他 | BV1ZLdaBoEu1 | PostgreSQL源码：ResourceOwner｜资源所有者｜PG 的 RAII｜注册资源、释放资源 | covers/050.jpg |
| 051 | 其他 | BV13to4BMEX4 | PostgreSQL源码：mmgr｜内存上下文具体实现｜C语言如何实现多态｜三种内存管理对比｜PG学习交流群 | covers/051.jpg |
| 052 | 执行 | BV1PS9yBKEoi | PostgreSQL源码：Executor｜执行器｜多态调用执行器｜init-run-end｜PG学习交流群 | covers/052.jpg |
| 053 | 存储 | BV1dPdGBeEtN | PostgreSQL源码：Buffer｜源码解析数据缓冲区 BufferBlocks｜PG学习交流群 | covers/053.jpg |
| 054 | 存储 | BV1xkd3BUEsH | PostgreSQL源码：Buffer｜源码解析数据缓冲区 BufferBlocks｜PG学习交流群｜尽量不啰嗦版 | covers/054.jpg |
| 055 | 存储 | BV1dN5t6CES1 | PostgreSQL源码：Buffer｜源码解析时钟扫描页面置换算法 clock sweep｜PG学习交流群 | covers/055.jpg |
| 056 | 存储 | BV1QK5G6oEY7 | PostgreSQL源码：Buffer｜源码解析缓存管理方式｜PG学习交流群 | covers/056.jpg |
| 057 | 控制 | BV1BqV66jEE5 | PostgreSQL源码：WAL｜历史唯物主义｜基于日志的备份、恢复、PITR｜PG学习交流群 | covers/057.jpg |
| 058 | 其他 | BV1c9JA6YEWs | PostgreSQL源码：WAL｜正视历史｜基于日志的高可用｜容灾｜两地三中心｜PG学习交流群 | covers/058.jpg |
| 059 | 访问 | BV1ELjU6LEd1 | PostgreSQL源码：索引入门｜使用索引｜NBtree 🌲｜PG学习交流群 | covers/059.jpg |
| 060 | 访问 | BV1Bajo6vEFa | PostgreSQL源码：索引入门｜认识索引｜页面布局｜NBtree 🌲｜PG学习交流群 | covers/060.jpg |
| 061 | 访问 | BV1mhTu6tE8B | PostgreSQL源码：索引｜索引结构｜PG源码中如何回表｜IndexNext | covers/061.jpg |
| 062 | 访问 | BV1qBTc6DEcs | PostgreSQL源码：索引｜二分查找索引键｜B+树查找叶子节点｜索引扫描 | covers/062.jpg |
| 063 | 控制 | BV1SpNB6zEGy | PostgreSQL源码：WAL｜历史唯物主义｜日志写入核心函数｜PG学习交流群 | covers/063.jpg |
| 064 | 控制 | BV1csKs6REwD | PostgreSQL源码：WAL｜why FPW｜全量保存 page 是为了解决什么问题？｜ | covers/064.jpg |
| 065 | 控制 | BV1NhKY6XENj | PostgreSQL源码：WAL｜LSN｜LSN 要解决哪些问题？｜时间先后+空间位置 | covers/065.jpg |
| 066 | 其他 | BV1wA3w6uEKt | PostgreSQL源码：TOOL｜pg-page-viewer｜物理页面读取工具｜基于 pageinspect 扩展 | covers/066.jpg |
| 067 | 其他 | BV1VUbD6CEey | PostgreSQL源码：TOOL｜开源工具 pageviewer｜物理页面读取工具｜支持 page/wal | covers/067.jpg |
| 068 | 控制 | BV1yW836nEt2 | PostgreSQL源码｜WAL｜原子操作｜mini transaction | covers/068.jpg |
| 069 | 访问 | BV1vitP6GEuH | PostgreSQL源码｜存储引擎｜Heap｜HOT更新机制 | covers/069.jpg |
| 070 | 访问 | BV1RitP6GEi1 | PostgreSQL源码｜存储引擎｜Heap｜页面修剪机制入门 | covers/070.jpg |
| 071 | 其他 | BV1XvY266ESR | PostgreSQL源码｜核心数据结构 List｜数组而非链表 | covers/071.jpg |
| 072 | 其他 | BV1VvY26rEgM | PostgreSQL源码｜核心数据结构 List｜重点函数讲解 | covers/072.jpg |
| 073 | 其他 | BV19DYR6YEyn | PostgreSQL源码｜TOOL｜PageView｜堆表可视化工具 | covers/073.jpg |
| 074 | 访问 | BV1Zje564EBY | PostgreSQL源码｜Vacuum 机制简介｜从 dead 到 rewrite | covers/074.jpg |
| 075 | 访问 | BV15thn6YERz | PostgreSQL源码｜堆表｜VACUUM｜页面剪枝｜PagePrune | covers/075.jpg |
| 076 | 访问 | BV1YaaL6EEAm | PostgreSQL源码｜堆表｜VACUUM｜Freeze｜冻结防止环绕 | covers/076.jpg |
| 077 | 访问 | BV1MKa66VEab | PostgreSQL源码｜堆表｜VACUUM｜VM｜总结&可见性 | covers/077.jpg |
| 078 | 访问 | BV1vcHq6XEfN | PostgreSQL源码｜Access Method｜访问方法｜可扩展性｜存储引擎插件 | covers/078.jpg |
| 079 | 执行 | BV1sapm6KEup | PostgreSQL源码｜执行器｜Executor｜ExecProcNode｜生命周期｜多态调用 | covers/079.jpg |
| 080 | 执行 | BV1geJ26NExe | PostgreSQL源码｜执行器｜Executor｜核心数据结构｜PlannedStmt｜PlanState | covers/080.jpg |
| 081 | 执行 | BV1i2J46sE9W | PostgreSQL源码｜执行器｜Executor｜元组容器｜TupleTableSlot | covers/081.jpg |
| 082 | 执行 | BV1zPnA6fEiF | PostgreSQL源码｜执行器｜Executor｜表达式计算｜ExprState | covers/082.jpg |
| 083 | 执行 | BV1VwnK6ZE7J | PostgreSQL源码｜执行器｜Executor｜计算Where条件表达式 | covers/083.jpg |
| 084 | 执行 | BV1YYxy6UEiL | PostgreSQL源码｜执行器｜Executor｜Project 投影入门 | covers/084.jpg |
| 085 | 优化 | BV1dNxn6SEAq | PostgreSQL源码｜优化器｜Optimizer｜概览｜Plan 结构的上下文 | covers/085.jpg |
| 086 | 优化 | BV1v24P6rEPX | PostgreSQL源码｜优化器｜Optimizer｜概览｜查询执行框架 | covers/086.jpg |
| 087 | 优化 | BV1884G6sEzb | PostgreSQL源码｜优化器｜Optimizer｜概览｜核心结构体｜PlannerInfo | covers/087.jpg |
| 088 | 优化 | BV1d44z63ESr | PostgreSQL源码｜优化器｜Optimizer｜成本模型｜如何计算成本 | covers/088.jpg |
| 089 | 优化 | BV1UKW363E1s | PostgreSQL源码｜优化器｜Optimizer｜索引成本｜StartupCost | covers/089.jpg |
| 090 | 优化 | BV1uUW166EPp | PostgreSQL源码｜优化器｜Optimizer｜索引扫描总成本 | covers/090.jpg |
| 091 | 优化 | BV1nksN6jEwx | PostgreSQL源码｜优化器｜Optimizer｜排序成本 | covers/091.jpg |
| 092 | 优化 | BV1GZsN6KEsN | PostgreSQL源码｜优化器｜Optimizer｜选择率｜相关性｜基数 | covers/092.jpg |
| 093 | 优化 | BV1TLsY6BEfv | PostgreSQL源码｜优化器｜Optimizer｜JOIN｜嵌套循环｜物化 | covers/093.jpg |
| 094 | 优化 | BV1M5sY6uELB | PostgreSQL源码｜优化器｜Optimizer｜JOIN｜嵌套循环｜成本估算｜两阶段 | covers/094.jpg |
| 095 | 优化 | BV1a1ysz9E2P | PostgreSQL源码｜优化器｜Optimizer｜JOIN｜索引嵌套循环 | covers/095.jpg |
| 096 | 优化 | BV18DysznE6i | PostgreSQL源码｜优化器｜Optimizer｜JOIN｜MERGE｜HASH | covers/096.jpg |
| 097 | 优化 | BV1Njy3zTEH6 | PostgreSQL源码｜优化器｜Optimizer｜JOIN｜动态规划｜遗传算法阈值 | covers/097.jpg |
| 098 | 优化 | BV1fh1JzQEQj | PostgreSQL源码｜优化器｜Optimizer｜并行扫描源码逻辑 | covers/098.jpg |
| 099 | 优化 | BV1Jh1JzXE3C | PostgreSQL源码｜优化器｜Optimizer｜并行扫描源码解析 | covers/099.jpg |
| 100 | 其他 | BV1LS12zsEFi | PostgreSQL源码｜里程碑｜100期｜总结｜规划+收获+规划 | covers/100.jpg |
