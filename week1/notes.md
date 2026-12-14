# Week 1 Notes: What the LLM got right and wrong

**Setup:** Groq (`openai/gpt-oss-120b`), temperature 0, with two tools: `get_price` and `get_ratios`.
**Question:** "Is TCS more profitable than Infosys right now?"

## What it got right
- **It used tools instead of guessing.** It called `get_ratios` for both `TCS.NS` and `INFY.NS`
  before answering, as the system prompt asked ("Never guess numbers").
- **The tickers were correct.** It added the `.NS` suffix on its own.
- **The numbers matched the tool output exactly.** TCS margin 18.22%, Infosys 16.22%.
  It didn't change or round them.
- **The structured output was clean.** The Pydantic `Verdict` schema forced a verdict,
  the numbers used and one line of reasoning, so the answer is easy to check.
- **It didn't make up missing data.** When I asked "What was TCS's revenue in 2019?",
  which no tool can answer, it said no data source was available instead of
  guessing a number.

## Where it guessed or fell short
- **It used one metric only.** It decided "more profitable" from profit margin alone, and ignored
  the P/E and debt-to-equity it had already fetched. A real analyst would also look at absolute profit,
  ROE and the trend over several years. It didn't say it was missing these.
- **"Right now" is misleading.** yfinance margins are trailing figures (past ~12 months),
  not live data, but the verdict presents them as current.
- **It tried to call a tool that didn't exist.** Before I finished `get_ratios`, the tool returned
  an error. In the final "answer in the required format" step, the model then tried to call
  `get_ratios` again even though no tools were available in that step. Groq rejected it
  (`tool_use_failed`). The model doesn't handle tool errors well. It retries instead of
  saying it lacks the data.

## What I'd change
- Make the prompt require a comparison on at least 2–3 metrics, and require it to say
  which data is missing.
- Make the agent say "no data available" when a tool returns an error or `None`,
  instead of retrying or guessing.