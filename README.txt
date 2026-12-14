DATAQUEST MYSQL ACADEMY V4

Install / update:
1. Extract this ZIP.
2. Upload index.html, manifest.webmanifest, sw.js and icon.svg to your existing GitHub repository, replacing the previous versions.
3. Commit changes and wait for GitHub Pages to deploy.
4. Open the published URL once while online so the SQL engine files can be cached. Refresh or close/reopen the installed app.

Features:
- 30+ theory-first SQL topics, MySQL syntax, worked examples, business scenarios and independent challenges.
- Embedded SQL Lab using SQL.js (SQLite/WASM) with sample retail tables.
- Local execution, result grids, errors, result comparison, progress and XP.
- Original notes with links to MySQL docs, SQLBolt, ThoughtSpot/Mode, Use The Index Luke and Dataquest.

IMPORTANT DIALECT LIMITATION:
The teaching dialect is MySQL 8.x. The embedded engine is SQLite/WASM, not a MySQL server. A small compatibility layer supports common MySQL functions (CONCAT, YEAR, MONTH, DAY, DATE_FORMAT, DATEDIFF, IF, IFNULL, NOW/CURDATE, and LIMIT offset,count normalization). Many common SELECT/JOIN/GROUP BY/CTE/window queries run directly. MySQL-only syntax, DDL options, stored procedures, optimizer plans, locking and engine behaviour are not fully supported. Use a real MySQL 8.x instance to verify production MySQL syntax and performance concepts.

No API key or paid AI service is used. SQL execution happens locally in the browser.
Progress and the small practice database are stored locally on each device; they do not sync between phone and PC.
