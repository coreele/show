---
theme: seriph
layout: cover
# aspectRatio: 4/3
---

# PG NOTE

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 开源工具：物理页面可视化

## GitHub 开源工具 · pageview · 支持 page/wal

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 原子操作 · Atomic Action

## 原子操作和 WAL 日志的关系

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 存储引擎 · HOT update

## WHAT + WHY + HOW

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 存储引擎 · 页面修剪机制

## `heap_page_prune`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 空闲空间索引机制 · FSM

## Free Space Map 工作原理

<br><br><br>

---
layout: cover
class: text-left flex
---

# PG 底层数据结构 · List

## 链表？NO！数组！

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 底层数据结构 · List

## 核心函数解析

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 堆表可视化工具 · PageView

## Vibe Coding 项目 · AI 工程

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# VACUUM 机制简介

## `prune --> vacuum --> vacuum full --> cluster`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# VACUUM 页面剪枝

## Page Prune 核心函数

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 事务ID环绕问题与 Freeze

## 边界控制事务 ID 概览

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# VACUUM & 可见性映射

## vacuum 总结 & vm fork

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

#  Access Method

## 访问方法与可扩展性

<br><br><br>


---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 执行器 Executor

## SQL | Optimize(Plan) | Executor | Result

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 执行器 核心结构

## `PlannedStmt` | `Plan`
## `QueryDesc` | `PlanState` | `EState`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 执行器 元组容器

## Executor: `TupleTableSlot`
## Storage: `HeapTupleData`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 执行器 表达式计算

## Compile: `ExecInitExpr`
## Execute: `ExecInterpExpr`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 执行器 Where 表达式

## Compile: `ExecInitExpr`
## Execute: `ExecInterpExpr`
## Where: `ExecQual`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 执行器 投影 执行过程

## 投影: Project
## Compile: `ExecInitResultSlot`
## Execute: `ExecProject`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 优化器 概览 Plan

## 最复杂的模块
## Planner
## Optimizer

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 优化器 UpperRelation

## `make_one_rel`
## `typedef enum UpperRelationKind`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 优化器 核心结构

## `PlannerInfo`
## `RelOptInfo`
## `Path`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 优化器 成本模型

## `cost_seqscan`
## `totalcost`
## `startupcost`

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: 索引扫描启动成本

## `cost_index`, `btcostestimate`, `indexStartupCost`

<br>

```sql
postgres=# EXPLAIN SELECT id, data FROM tbl WHERE data <= 240;
                                QUERY PLAN                                 
---------------------------------------------------------------------------
 Index Scan using tbl_data_idx on tbl  (cost=0.29..13.49 rows=240 width=8)
   Index Cond: (data <= 240)
```

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: 索引扫描总成本

## `path->path.startup_cost`
## `path->path.total_cost`

<br>

```sql
postgres=# EXPLAIN SELECT id, data FROM tbl WHERE data <= 240;
                                QUERY PLAN                                 
---------------------------------------------------------------------------
 Index Scan using tbl_data_idx on tbl  (cost=0.29..13.49 rows=240 width=8)
   Index Cond: (data <= 240)
```

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: Sort 排序成本

## `cost_sort`, `sort_mem`

<br>

```sql
postgres=# EXPLAIN SELECT id, data FROM tbl WHERE data <= 240 ORDER BY id;
                                   QUERY PLAN                                    
---------------------------------------------------------------------------------
 Sort  (cost=22.97..23.57 rows=240 width=8)
   Sort Key: id
   ->  Index Scan using tbl_data_idx on tbl  (cost=0.29..13.49 rows=240 width=8)
         Index Cond: (data <= 240)
```

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: 选择率 相关性 基数

## `selectivity`, `correlation`, `Cardinality`
## MCV, 直方图

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: JOIN 嵌套循环 物化

## `cost_rescan`, `cost_material`, `try_nestloop_path`

<br>

```sql
EXPLAIN SELECT * FROM tbl_a AS a, tbl_b AS b WHERE a.id = b.id;
                              QUERY PLAN                               
-----------------------------------------------------------------------
 Nested Loop  (cost=0.00..750230.50 rows=5000 width=16)
   Join Filter: (a.id = b.id)
   ->  Seq Scan on tbl_a a  (cost=0.00..145.00 rows=10000 width=8)
   ->  Materialize  (cost=0.00..98.00 rows=5000 width=8)
         ->  Seq Scan on tbl_b b  (cost=0.00..73.00 rows=5000 width=8)
```

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: JOIN 嵌套循环成本估算

## `initial_cost_nestloop`
## `add_path_precheck`
## `final_cost_nestloop`

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: JOIN 索引嵌套循环

## `cost_index`
## `try_nestloop_path`

<br>

```sql
EXPLAIN SELECT * FROM tbl_c AS c, tbl_b AS b WHERE c.id = b.id;
                                   QUERY PLAN                                   
--------------------------------------------------------------------------------
 Nested Loop  (cost=0.29..1885.50 rows=5000 width=16)
   ->  Seq Scan on tbl_b b  (cost=0.00..73.00 rows=5000 width=8)
   ->  Index Scan using tbl_c_pkey on tbl_c c  (cost=0.29..0.36 rows=1 width=8)
         Index Cond: (id = b.id)
```

<br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: MERGE/HASH JOIN

## `try_mergejoin_path`
## `try_hashjoin_path`

<br><br><br><br>


---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: JOIN 动态规划

## `standard_join_search`

<br>

## Path: `typedef struct JoinPath`
## Plan: `typedef struct Join`

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: 并行查询 1

<br>

```sql
EXPLAIN SELECT * FROM d WHERE id BETWEEN 1 AND 100;
                                     QUERY PLAN                                      
-------------------------------------------------------------------------------------
 Gather  (cost=1000.00..13906.10 rows=1 width=12)
   Workers Planned: 2
   ->  Parallel Seq Scan on d  (cost=0.00..12906.00 rows=1 width=12)
         Filter: ((id >= '1'::double precision) AND (id <= '100'::double precision))
```

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# 优化器: 并行查询 2

## `cost_gather`, 
## `ExecGather`

<br>

```sql
EXPLAIN SELECT * FROM d WHERE id BETWEEN 1 AND 100;
                                     QUERY PLAN                                      
-------------------------------------------------------------------------------------
 Gather  (cost=1000.00..13906.10 rows=1 width=12)
   Workers Planned: 2
   ->  Parallel Seq Scan on d  (cost=0.00..12906.00 rows=1 width=12)
         Filter: ((id >= '1'::double precision) AND (id <= '100'::double precision))
```

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 源码解析 100 期 · 总结篇

## 回顾、收获、规划

<br>

<br><br><br><br>


---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 源码学习笔记（开源）

<br>

## 视频: https://github.com/coreele/show
## 文档: https://github.com/coreele/pgnote

<br>

## 参考: https://www.interdb.jp/pg/index.html


<br><br><br><br>


---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 多进程架构

```sh
$ pstree -p 6541
-+= 00001 root /sbin/launchd
 \-+= 06541 postgres /usr/local/pgsql/bin/postgres -D data
   |--= 06542 postgres postgres: io worker 0
   |--= 06543 postgres postgres: io worker 1
   |--= 06544 postgres postgres: io worker 2
   |--= 06545 postgres postgres: checkpointer
   |--= 06546 postgres postgres: background writer
   |--= 06548 postgres postgres: walwriter
   |--= 06549 postgres postgres: autovacuum launcher
   |--= 06550 postgres postgres: walsummarizer
   |--= 06553 postgres postgres: logical replication launcher
   |--= 08412 postgres postgres: postgres testdb [local] idle
   \--= 08482 postgres postgres: postgres testdb [local] idle in transaction
```

<br><br><br><br>


---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# PG 源码目录概览

## 编译、安装、启动、调试


<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# Select 语句如何执行

## fork, 解析，优化，执行，访问，存储

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# tcop 协议调度层

## Simple Query, Parse, Bind, Execute

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# Parser 语法解析

```c
extern List *raw_parser(const char *str, RawParseMode mode);

extern Query *parse_analyze_fixedparams(RawStmt *parseTree, const char *sourceText,
										const Oid *paramTypes, int numParams, QueryEnvironment *queryEnv);
                    
/* Hook for plugins to get control at end of parse analysis */
typedef void (*post_parse_analyze_hook_type) (ParseState *pstate,
											  Query *query,
											  JumbleState *jstate);
extern PGDLLIMPORT post_parse_analyze_hook_type post_parse_analyze_hook;
```

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr><br>

# Optimizer 优化器概览

```c
SQL ---- Query  ---- Path(s)  ---- Plan
```

```c
PlannedStmt *
planner(Query *parse, const char *query_string, int cursorOptions,
		ParamListInfo boundParams)
{
	PlannedStmt *result;

	if (planner_hook)
		result = (*planner_hook) (parse, query_string, cursorOptions, boundParams);
	else
		result = standard_planner(parse, query_string, cursorOptions, boundParams);
	return result;
}
```

<br><br><br><br>

---
layout: cover
class: text-left flex
---

<div class="text-5xl my-6"> PostgreSQL 源码学习 </div>

<hr>

# Executor 执行器概览

```c
/* Loop until we've processed the proper number of tuples from the plan. */
for (;;)
{
    /* Reset the per-output-tuple exprcontext */
    ResetPerTupleExprContext(estate);

    /* Execute the plan and obtain a tuple */
    slot = ExecProcNode(planstate);

    /* send the tuple somewhere */
    dest->receiveSlot(slot, dest)

    current_tuple_count++;
    if (numberTuples && numberTuples == current_tuple_count)
        break;
}
```

<br><br><br>
