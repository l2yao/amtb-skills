# AMTB corpus: top-level categories

Verified Dec 26, 2026 against `menu.json` in the local clone
(`~/workspace/amtb/amtb/menu.json`, root category 淨空老和尚) and the
category folders under `~/workspace/amtb/amtb/`. Topic names below are
the per-topic JSON files found in each category folder on disk; the
actual series folders live under `doc/<category>/<topic>/`.

Counts in `menu.json` and in `AGENTS.md` go stale as the corpus grows
weekly; treat them as a baseline, never as current.

## The ten categories

1. **認識佛教** — 佛教使命, 佛法人生, 寺院教育, 認識佛陀教育
2. **三皈五戒** — 三皈傳授, 五戒十善
3. **入門經典** — 十善業道經, 地藏菩薩本願經, 太上感應篇, 沙彌律儀, 阿難問事佛吉凶經
4. **淨土五經一論** — 往生論, 念佛圓通章, 普賢行願品, 淨土念佛法門, 無量壽經, 觀無量壽佛經, 阿彌陀經
5. **大乘經論** — 佛說八大人覺經, 修華嚴奧旨妄盡還源觀, 八十華嚴, 四十華嚴, 楞嚴經, 法華經
6. **其他經律論** — 其他經典, 律宗, 法相唯識, 金剛般若
7. **社會教育** — 仁愛和平講堂, 傳統文化, 因果教育, 多元文化, 宗教典籍
8. **祖師大德** — 中峰大師, 倓虛法師, 僧燦大師, 印光大師, 夏蓮居老居士, 弘一大師, 惠能大師, 李炳南老居士, 永嘉大師, 蕅益大師, 行策大師, 雲谷大師
9. **講經培訓** — 內典研學, 培訓班開示
10. **開示問答與活動** — 地區開示, 基礎佛學, 學佛答問, 弘法紀實專題紀念影片, 早餐開示, 精選節錄, 電台弘法

## In scope for future syncs

- **佛號和讀誦** — 佛號, 讀誦. Exists on amtb.tw and in the clone;
  not yet part of the weekly sync.

## Ignore

- **開示與問答** — legacy duplicate of 開示問答與活動; ignore it.

## Note

- `menu.json` lists 5 subcategories under 大乘經論, but 6 topic JSON
  files exist on disk (the list above). The on-disk list is what the
  sync tools see; the menu count is stale.
