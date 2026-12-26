# AMTB Skills

[![Validate skills](https://github.com/l2yao/amtb-skills/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/l2yao/amtb-skills/actions/workflows/validate-skills.yml)

Agent skills for reading, understanding, and maintaining the four LLM wikis. Each skill stands alone and first teaches an agent how to open one wiki, find its way around, understand what it contains, and answer a question grounded in the actual teachings — then how to keep it current with the weekly sync, verification, and reviewed pull request workflow for that wiki. All four share the same rules: sync weekly on Mondays at 09:45 Toronto time, push only through the GitHub connector, and open a pull request that the user merges. No skill ever merges its own pull request.

- [xwcz-llm-wiki](xwcz-llm-wiki/) — Maintain the XWCZ 熏聞成種 wiki: run the weekly sync from api.xwcz.org, verify transcripts, and publish through a reviewed pull request.
- [amtb-llm-wiki](amtb-llm-wiki/) — Maintain the AMTB LLM wiki of 淨空老法師 teachings, sync the raw corpus from amtb.tw, ingest series, and publish through reviewed pull requests.
- [xiuliuhe-llm-wiki](xiuliuhe-llm-wiki/) — Maintain the xiuliuhe LLM wiki of 修六和 and 刘素云 teachings, from weekly sync through a reviewed pull request.
- [hwadzan-llm-wiki](hwadzan-llm-wiki/) — Sync, verify and publish the hwadzan LLM wiki from the amtb.tw corpus through a reviewed pull request.
