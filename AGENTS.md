REPO RULES TO ABIDE TO:
1. NEVER OPEN A BRANCH. YOUR BRANCHES WILL BE AUTOMATICALLY DELETED WITHOUT CONSIDERATION.
2. Save prices as CSV, comma separated, one file per store and day inside `InflationItems/Datas/<Category>/<Store>/`. Wrap values that contain a comma in double quotes, for example `"₺295,00"`.
3. Put the date in the file name as `YYYY-MM-DD`, for example `karaca_2026-10-06.csv`. The index script finds files by this pattern and skips other date formats such as `2026_10_06` or `06.10.2026`.
4. The header must contain a `product_name` , `price` , `category_number` and `sub_category_number` column  Files without them are not read and deleted every week by repo admins.
5. Pull regularly, and always before you push.
6. Do not put any file thats not in your category's codes folder (`InflationItems/Codes/<Category>/<Store>/`) or datas folder. those files will be deleted by repo admins.
7. Do NOT force push or squash git history. You will be kicked from the repo PERMANENTLY if you do so.
8. NEVER commit private or server-specific information (IP addresses, server usernames/paths, passwords, SSH keys, or API tokens). Use placeholders or environment variables instead.
