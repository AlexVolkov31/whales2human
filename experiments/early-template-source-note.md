## Year conflict before S02 scoring

Commit 1339fdf ran the S01 pass and stopped while parsing S02. One
Pacific row has date 1986-06-03 and year field 1987. We cannot establish
its holdout year, so exclude that row and log its locator before scoring
S02. No Pacific predictions were made before this change. Keep all
forecast and scoring rules and rerun S01 unchanged.
