-- Compare recorded packet loss across sample paths.
SELECT path,ROUND(100.0*(sent-received)/NULLIF(sent,0),1) AS loss_pct
FROM observations
ORDER BY loss_pct DESC;
