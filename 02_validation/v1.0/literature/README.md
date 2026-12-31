# Replay of the announcement screen

In a temporary directory put a checkout of [rss_fetch](https://github.com/ehijano/rss_fetch/tree/c0012f3bb6bdfa34d7f57a2edc1434ab94542df5) named "feeds" and a checkout of [math-daily](https://github.com/YijieMiao/math-daily/tree/81f3bb34640714a8230b42ebd0d17c1137962c58) named "daily". Pin both to the indicated commits. Use **only** the ten feed directories listed in summary.json. Run the following from the temporary directory with PAPER pointing to the edition root.

~~~sh
git -C feeds sparse-checkout set rss_data/{cs.CG,cs.DM,cs.DS,math.AT,math.CO,math.DG,math.GN,math.GT,math.MG,math.PR}
python3 "$PAPER/03_reproducibility/screen.py"
cmp summary.json "$PAPER/02_validation/v1.0/literature/summary.json"
cmp candidates.tsv "$PAPER/02_validation/v1.0/literature/candidates.tsv"
~~~

The XML files span March 5, 2024 through December 29, 2026. The dates are archive dates, not publication dates. One file (math.AT on April 24, 2024) contains an HTTP 503 error page. The secondary archive includes new, replacement and cross-listed items. Use the union of IDs, not the sum of category counts. Missing days and terms outside the filter remain possible. The labels "wide" and "close" describe string matches. Only the comparisons in PRIORITY.md have substantive assessments.
