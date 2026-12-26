# AMTB Skills

Agent skills for maintaining the four LLM wikis. Each skill stands alone and teaches an agent the weekly sync, verification, and reviewed pull request workflow for one wiki. All four share the same rules: sync weekly on Mondays at 09:45 Toronto time, push only through the GitHub connector, and open a pull request that the user merges. No skill ever merges its own pull request.

- [xwcz_llm_wiki](xwcz_llm_wiki/) — Maintain the XWCZ 熏聞成種 wiki: run the weekly sync from api.xwcz.org, verify transcripts, and publish through a reviewed pull request.
- [amtb_llm_wiki](amtb_llm_wiki/) — Maintain the AMTB LLM wiki of 淨空老法師 teachings, sync the raw corpus from amtb.tw, ingest series, and publish through reviewed pull requests.
- [xiuliuhe_llm_wiki](xiuliuhe_llm_wiki/) — Maintain the xiuliuhe LLM wiki of 修六和 and 刘素云 teachings, from weekly sync through a reviewed pull request.
- [hwadzan_llm_wiki](hwadzan_llm_wiki/) — Sync, verify and publish the hwadzan LLM wiki from the amtb.tw corpus through a reviewed pull request.
