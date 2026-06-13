# Case Study: Marketplace Operations Analytics

> **Classification:** Portfolio Project · SQL + BI  
> **Estimated Duration:** 2–4 weeks (part-time)  
> **Tools:** PostgreSQL, Power BI or Tableau, Git  
> **Dataset:** Brazilian E-Commerce Public Dataset by Olist (Kaggle)

---

## Scenario

It is your first week as a Junior Data Analyst at **Cartero**, a growing online marketplace that connects small merchants with customers across a large, geographically dispersed country. The platform handles everything from listing to payment processing to last-mile delivery through third-party logistics partners.

The **VP of Operations** has requested an analytics brief. The company has been scaling rapidly — order volume tripled over the past year — but operational cracks are showing: late deliveries, inconsistent seller performance, rising customer complaints, and unclear patterns in payment behavior. Leadership wants to understand what is actually happening before making decisions about which sellers to invest in, where to expand logistics partnerships, and how to reduce churn.

You have been given a historical operations dataset covering approximately 100,000 orders across two years. It contains nine related files spanning orders, customers, sellers, products, payments, reviews, and geography.

Your job is not to guess. Your job is to let the data answer.

---

## Your Deliverables

By the end of this case study, you will have produced:

1. A **framing document** — the questions you are answering and the decisions they inform  
2. A **data profile** — a hand-drawn ER diagram and a written schema audit  
3. A **PostgreSQL database** — designed, loaded, and rebuildable from scratch  
4. A **cleaning log** — every anomaly found, every decision justified with a query  
5. A **set of analytical queries** — answering each framed question using progressively advanced SQL  
6. A **dashboard** — built in Power BI or Tableau, communicating findings to a non-technical audience  
7. A **documented repository** — README, run instructions, and a findings summary a stranger can reproduce  

---

## Rules of Engagement

These are not suggestions. They are the constraints that make this exercise build skill rather than produce an artifact.

**No AI-generated code.** You do not paste a problem into a chat and receive a query. You do not ask for schema designs, cleaning scripts, or chart recommendations. If you are stuck, you read the PostgreSQL documentation, search for the *concept* (not the copy-paste solution), and form your own query. AI is permitted only after you have written down what you tried and why you think it failed — and only for explanation, never for generation.

**Git from the first file.** Initialize the repository before you write your first SQL statement. Commit at every meaningful checkpoint. The commit history is itself a signal of how you work.

**No skipping stages.** Each stage has a gate test. You do not advance until you can pass it without referencing your own notes. The stages exist in this order because each one depends on the previous one being done properly.

**Write before you query.** Every question is written in plain language before you touch SQL. Every cleaning decision is documented before you move to analysis. Every chart title is written before you open the BI tool. The writing forces clarity; the code follows.

---

## The Dataset

**Source:** [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)  
**Size:** ~100,000 orders, 9 CSV files  
**Time range:** You will discover this during profiling.  
**License:** CC BY-NC-SA 4.0

Download the dataset. Do not open the files yet. Read the Kaggle page's description and the data dictionary — nothing else. You will profile the actual data yourself in Stage 2.

Note on the data's origin: this is a Brazilian dataset. The analytical skills you build here — schema design, data profiling, SQL query construction, dashboard communication — are identical regardless of the data's country. The pipeline is the transferable asset. Once internalized, you will apply it to any dataset, including Philippine public data, for a second portfolio piece.

---

## Stage 1 — Frame

### Objective
Define the analytical scope before you see the data.

### Requirements
Write a framing document (a plain text or markdown file committed to your repo) containing:

- **The decision context.** Who is the audience (the VP of Operations)? What kinds of decisions are they trying to make? What would change if they had the answers?
- **Five specific questions.** Each question must have:
  - A **subject** (what entity or process you are examining)
  - A **metric** (what you are measuring)
  - A **comparison** (across what dimension — time, geography, category, seller tier)
  - A **decision it informs** (what the stakeholder would do differently based on the answer)

### Constraints
- Do not open the CSV files. Do not look at column names. You may read the Kaggle description to understand what the business does, but your questions must come from the business problem, not from what columns happen to exist.
- Do not write more than five questions. Scope discipline is part of the skill.

### Examples of insufficient framing
- "What are the total sales?" — No comparison, no decision.
- "Explore the data and find insights." — This is not a question.
- "Which product category sells the most?" — No decision context. Who cares, and what would they do about it?

### Gate Test
Read your five questions aloud. For each one, you can name: (1) the subject, (2) the metric, (3) the comparison dimension, and (4) what a VP would decide differently based on the answer. If any question fails this test, rewrite it before proceeding.

---

## Stage 2 — Profile

### Objective
Understand every table, column, and relationship in the dataset — before writing a single analytical query.

### Requirements
For each of the nine CSV files, document:

- **Table name and purpose** — what real-world entity or event does it represent?
- **Grain** — what does one row mean? (One order? One item within an order? One payment installment? Be precise.)
- **Column inventory** — for every column: its name, apparent data type, what it represents, and whether it contains nulls, duplicates, or unexpected values.
- **Row count and time coverage** — how many records, what date range.
- **Key columns** — which column(s) uniquely identify a row, and which are foreign keys pointing to other tables.

Then produce:

- **An entity-relationship diagram.** Draw it by hand or use a diagramming tool. It must show all nine tables, their primary keys, and the foreign key relationships between them. Pay attention to which tables connect directly and which require an intermediate table to join.
- **A "surprises" list.** At least three things about the data that do not match your initial assumptions. Every dataset has them. If you found zero, you did not look hard enough.

### Constraints
- Use only basic inspection for profiling: `head`, `wc -l`, `csvtool`, or equivalent command-line tools, or load into a spreadsheet temporarily. The goal is understanding, not analysis.
- Do not write analytical queries yet.
- Do not read other people's analyses of this dataset. The profiling skill only forms if you discover the structure yourself.

### Gate Test
Close all files. From memory, sketch the nine tables and how they connect. Name the grain of each table. Name one column in the dataset that behaves differently than you would expect. If you cannot do this, reopen the files and keep profiling.

---

## Stage 3 — Model and Load

### Objective
Design a relational schema in PostgreSQL and load all nine files into it.

### Requirements

- Write `CREATE TABLE` statements for every table. Specify:
  - Column names (you may rename for consistency if the originals are unclear)
  - Data types — choose deliberately. Dates must be date or timestamp types. Money must be numeric, not text. IDs may be text or integer depending on format. Do not default everything to `VARCHAR`.
  - Primary keys
  - Foreign key constraints where appropriate
  - `NOT NULL` constraints where the data supports them

- Write a load script (SQL `\copy` commands or a shell script wrapping `psql`) that ingests all nine CSVs into the tables you defined.

- Organize your repo. Suggested structure:

```
project-root/
├── data/               # Raw CSVs (gitignored if large)
├── sql/
│   ├── schema.sql      # CREATE TABLE statements
│   ├── load.sql        # COPY/import commands
│   ├── clean.sql       # Stage 4 cleaning queries
│   └── analysis.sql    # Stage 5 analytical queries
├── docs/
│   ├── framing.md      # Stage 1
│   ├── profile.md      # Stage 2
│   ├── cleaning-log.md # Stage 4
│   └── findings.md     # Stage 7
├── dashboard/          # Power BI (.pbix) or Tableau (.twbx) files
├── README.md           # Stage 7
└── .gitignore
```

### Constraints
- Your schema must enforce referential integrity where the data allows it. If a foreign key relationship fails on load, investigate why — do not simply remove the constraint. The failure is data you need to understand.
- Do not use an ORM, pandas, or any abstraction layer. Raw SQL and `psql` only. The point is to feel the schema under your hands.

### Gate Test
Run `DROP SCHEMA public CASCADE; CREATE SCHEMA public;` — then rebuild everything from your scripts with a single documented command. If it fails, your pipeline is not reproducible. Fix it until it works cleanly.

---

## Stage 4 — Clean and Validate

### Objective
Find every data quality issue, handle it explicitly, and prove your handling with queries.

### Requirements
Write a cleaning log (markdown file) with one entry per issue found. Each entry must contain:

- **What you found** — the anomaly, in plain language
- **The query that proves it** — the SQL that surfaces the issue
- **Your decision** — what you did about it (kept, removed, imputed, flagged) and why
- **The validation query** — the SQL that proves your fix worked

At minimum, investigate the following categories. You will likely find issues in most of them:

- **Duplicate rows** — Are there exact duplicates? Are there logical duplicates (same order, same product, different row IDs)?
- **Null values** — Which columns have nulls? Are they structurally expected (e.g., review comments are optional) or data quality failures?
- **Orphan records** — Are there orders with no matching items? Items with no matching orders? Payments with no matching orders?
- **Type/format issues** — Are dates parseable? Are monetary values consistent? Are categorical values clean or do they contain typos/variations?
- **Logical consistency** — Do timestamps follow a logical sequence (purchase → approval → shipping → delivery)? Are there negative delivery times? Zero-value orders?
- **Referential integrity** — Do all foreign keys resolve? Which ones don't, and what does that mean?

### Constraints
- Do not clean silently. Every transformation must be documented. "I removed 47 rows where X" is only valid if followed by the query that identified them and the rationale for removal versus imputation.
- Do not over-clean. Not every null needs filling. Not every outlier needs removal. The discipline is in justifying the decision, not in maximizing cleanliness.
- Create your cleaning operations as SQL statements in `clean.sql`, not as manual edits to the CSVs.

### Gate Test
A colleague reads your cleaning log without access to the database. They can identify every data quality issue, understand your reasoning, and predict what the data looks like after cleaning. If the log requires the reader to run queries to understand it, the documentation is insufficient.

---

## Stage 5 — Query

### Objective
Answer every question from Stage 1 using SQL, exercising progressively advanced techniques.

### Requirements

Return to your five framed questions from Stage 1. For each question, write one or more SQL queries that produce the answer. Save all queries in `analysis.sql` with clear comments identifying which question each query addresses.

Your queries, taken as a whole, must demonstrate the following techniques. Not every query needs every technique, but across the full set, all must appear:

**Required techniques:**

- Multi-table `JOIN` (at minimum: three tables in one query)
- `GROUP BY` with aggregate functions
- `HAVING` clause
- Subquery (correlated or uncorrelated)
- Common Table Expression (`WITH` / CTE)
- Window function (`ROW_NUMBER`, `RANK`, `LAG`, `LEAD`, `SUM() OVER`, or similar)
- Date/time arithmetic (intervals, date truncation, extraction)
- `CASE` expression for conditional logic
- `COALESCE` or `NULLIF` for null handling

**Stretch techniques (not required, but attempt at least two):**

- Self-join
- Recursive CTE
- Percentile or median calculation
- Rolling average or cumulative sum using window frames
- Pivoting results using conditional aggregation
- Correlated subquery in a `SELECT` clause

### Constraints
- Build every query from an empty file. Do not copy-paste from your cleaning queries and modify. Start blank, think through the logic, write it.
- When a query does not return what you expect, decompose it. Run the innermost subquery alone. Check the join output before aggregating. Print intermediate results. Do not add clauses randomly until it works.
- Comment each query: what question it answers, what it returns, and any assumptions it makes.

### Gate Test
Someone gives you a sixth question about this dataset — one you have never seen before. You write the query from a blank file, with no reference to your previous work, and it returns a correct result. If you cannot do this, you have memorized patterns rather than internalized the logic. Go back and rebuild your weakest queries from scratch.

---

## Stage 6 — Communicate

### Objective
Build a dashboard that communicates your findings to the VP of Operations — someone who will never read your SQL.

### Requirements

Build a dashboard in **Power BI** (recommended for PH job market alignment) or **Tableau** (acceptable alternative). The dashboard must:

- Contain **no more than six visuals**. Every chart must answer one of your framed questions. If a chart does not directly serve a question, remove it.
- Have **titles that state the finding, not the metric.** "Late deliveries concentrate in the North and Northeast" — not "Delivery Time by Region." The title is the insight. The chart is the evidence.
- Include **at least one filter or slicer** that allows the viewer to explore a dimension (time period, product category, region).
- Use **consistent, intentional formatting.** One color palette. Aligned axes. No 3D charts, no pie charts with more than four slices, no dual-axis charts unless the relationship is genuinely meaningful.
- Contain a **summary text box** (2–3 sentences) stating the single most important finding and its implication for the business.

### Constraints
- Do not build the dashboard by dragging every available column onto the canvas and seeing what looks interesting. Start with your questions, decide which visual type answers each one, then build only those.
- Do not use more than two chart types unless a third is genuinely necessary. Simplicity is a feature, not a limitation.
- Do not add a chart just because the data supports it. The discipline is in what you leave out.

### Gate Test
Show the dashboard to someone who knows nothing about this dataset. They look at it for thirty seconds. Then they tell you: (1) what the main finding is, and (2) one specific thing the company should do about it. If they cannot do both without your narration, the dashboard is not communicating. Redesign it.

---

## Stage 7 — Document

### Objective
Make the entire project reproducible and presentable.

### Requirements

Write a `README.md` at the root of your repository containing:

- **Project title and one-sentence summary** — what this project does, in plain language
- **The business question** — what decision this analysis supports
- **Dataset source** — with link, license, and a note on what the data contains
- **How to reproduce** — step-by-step instructions for setting up the database, loading data, running queries, and viewing the dashboard. A stranger with PostgreSQL installed should be able to follow these and arrive at your results.
- **Key findings** — 3–5 findings in plain language, each tied to a business recommendation. No jargon. No SQL. Written for the VP.
- **What I would do differently** — a brief, honest reflection on what you would change, add, or improve if you had more time. This is not self-deprecation. It signals to a hiring manager that you can self-evaluate.

Write a `findings.md` in your docs folder containing a longer-form summary (500–800 words) of your analysis, structured around the five framed questions: what you asked, what you found, and what it means.

### Constraints
- Do not describe your process ("First I loaded the data, then I cleaned it..."). Describe the results. The process is visible in the code and commit history.
- Do not include SQL in the README. Link to the file instead.
- Do not pad. If a finding is one sentence, let it be one sentence. Length does not equal quality.

### Gate Test
A person who has never seen your project clones the repository, follows the README, and reproduces your results. If they cannot, the documentation has gaps. Ask someone to try. Their confusion is your feedback.

---

## Stretch Challenges

If you complete all seven stages and want to push further, attempt one or more of the following. These are not required for a complete portfolio piece, but each one sharpens a different edge.

**A. Cohort analysis.** Segment customers by their first purchase month and track retention (repeat purchase rate) across subsequent months. This requires self-joins, date arithmetic, and careful definition of "repeat customer" — which is not straightforward in this dataset. The skill: thinking about users over time, which every product company cares about.

**B. Seller scorecarding.** Build a composite seller quality score combining delivery timeliness, review ratings, order volume, and cancellation rate. Weight the components, rank sellers, and identify the bottom 10% for potential removal. The skill: translating a business concept ("seller quality") into a quantifiable, defensible metric.

**C. Geographic delivery analysis.** Calculate estimated vs. actual delivery time deltas by state. Identify regions where logistics consistently underperform. Cross-reference with seller locations to surface seller-buyer distance as a factor. The skill: spatial reasoning with tabular data and multi-variable analysis.

**D. Payment behavior segmentation.** Analyze payment installment patterns — who pays in full, who splits across many installments, and whether payment behavior correlates with order value, product type, or geography. The skill: behavioral segmentation using SQL, which is directly applicable to fintech and e-commerce analytics roles.

---

## After This Project

When you can run a new dataset through these seven stages without referencing this document, you own the pipeline. The next step is applying it to a Philippine public dataset — DepEd enrollment data, PSA labor statistics, or CMCI competitiveness indicators — where the data is flatter and messier in different ways, and the domain knowledge is yours. That second project proves both the skill and the local relevance. Together, they form a portfolio that covers the two things hiring managers in the Philippine data market are looking for: technical execution and contextual judgment.

---

*This case study was designed as a self-directed learning exercise. The structure is the guide. The implementation is yours.*
