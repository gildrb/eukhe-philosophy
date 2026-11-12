# Sources: Victor Taelin on AI, code, proofs and his bets

Primary sources only. Post text fetched verbatim through `api.fxtwitter.com/VictorTaelin/status/<id>` (same id as the x.com link); dates are the post's `created_at` in UTC. Web pages and READMEs have no publish date; the date given is the retrieval date (2026-11-12), marked `retrieved`. Gist dates come from the GitHub API. `[...]` marks a cut inside a quote; markdown bold on web pages is dropped; everything else is verbatim, typos included.

Tags: ASSERTS = claim about the present or past. PREDICTS = claim about the future (date given if he gives one).

## Quotes

1. "Two days ago, I confidently claimed that "GPTs will NEVER solve the A::B problem". I believed that: 1. GPTs can't truly learn new problems, outside of their training set, 2. GPTs can't perform long-term reasoning, no matter how simple it is." [...] "My initial claim was absolutely WRONG - for which I apologize. I doubted the GPT architecture would be able to solve certain problems which it, with no margin for doubt, solved."
   - https://x.com/VictorTaelin/status/1777049193489572064 | 2024-04-07 | ASSERTS (retraction) | LLM capability

2. "Even with all these tricks, the general problem is still exponential, but, by greatly optimizing the cost of a guess (all the way to <1 interaction), and with massive compute, this "dumb" approach can discover programs and proofs that would otherwise be intractable."
   - https://x.com/VictorTaelin/status/1819774880130158663 | 2024-08-03 | ASSERTS | program search

3. "SupGen is a generative coding AI... except it isn't an AI. There is no model, there is no pre-training. You just give it some examples, and it gives you a program. It runs locally, in a single-core CPU. Oh, and it can also prove theorems."
   - https://x.com/VictorTaelin/status/1881392823246729640 | 2025-01-20 | ASSERTS | SupGen

4. "DO NOT INVEST IF: [...] - You think AGI and ARC AGI are the same thing - You feel like LLMs will achieve AGI in 2025-2026"
   - https://x.com/VictorTaelin/status/1885328571410853951 | 2025-01-31 | PREDICTS (implied: LLMs do not reach AGI in 2025-2026) | AGI timing

5. "AI development has become primarily an optimization challenge." [...] "Our ambitious goal is to create a purely symbolic AI architecture that replaces computationally heavy operations—like matrix multiplications and gradient descent—with efficient symbolic alternatives."
   - https://gist.github.com/VictorTaelin/5d42e97684ff81f7e507aa5c149b2a64 (hoc_thesis.md) | created 2025-03-02, updated 2026-09-25 | ASSERTS + bet | symbolic AI

6. "being able to generate code that quickly, without a model, and in a way that, unlike LLMs, is guaranteed to be pass the tests, sounds very handy." [...] "if we want to actually beat ARC-AGI and build a real AI architecture, we really need to figure out how to compose solutions more efficiently. This is the main challenge and a big open problem."
   - https://x.com/VictorTaelin/status/1904727018899439853 | 2025-03-26 | ASSERTS | program synthesis

7. "we believe "AGI" could already be developed by just scaling the GPT architecture, but it would take a prohibitive amount of money; i.e., several times the global GDP. So, our approach is purely efficiency-driven" [...] "we won't use neural networks, at all. No matmuls, backprop or gradients."
   - https://gist.github.com/VictorTaelin/fb27b8017102eb95fc819ba1d55d60e7 (old_desc.md) | 2025-06-13 | ASSERTS + bet | AGI path

8. "Instead, we'll train/fine-tune a *model* to use NeoGen internally, as its "brain", when it needs to reason. It will be the first coding model that is integrated with a supercharged automated theorem prover, like a "reasoning calculator". We'll then launch it as a fully fledged product that reflects how I predict people will code in the future."
   - https://x.com/VictorTaelin/status/1933548397899739371 | 2025-06-13 | PREDICTS ("launch this model by EOY" 2025) | hybrid model + search

9. "the goal is to make Bend THE best programming language for the upcoming AI era. [...] plus, it will write most of the code for you (via NeoGen and LLMs)."
   - https://x.com/VictorTaelin/status/1935328258058342512 | 2025-06-18 | PREDICTS | Bend role

10. "- LLMs are BAD at proving theorems (glad we have NeoGen) - LLMs make too many annoying syntax errors - We might fine-tune Kimi K2 on Bend2"
    - https://x.com/VictorTaelin/status/1945497309573251320 | 2025-07-16 | ASSERTS (later contradicted by 21, 40) | LLM proving

11. "Think of Lean, except you can put a "hole" anywhere in the program, and the compiler will fill that hole for you, in a way that all tests and proofs pass." [...] "You can use it to write your programs with AIs (the whole thing is optimized, from scratch, to be used by agents)"
    - https://x.com/VictorTaelin/status/1957775213053022614 | 2025-08-19 | PREDICTS (design plan) | synthesis inside the language

12. "I've then spawned 3 instances and asked them to debug, and only stop when the output is correct. I even gave them tools to compare the execution step by step. All 3 failed. I guess this is the limit..."
    - https://x.com/VictorTaelin/status/1962157405573177577 | 2025-08-31 | ASSERTS | agent limits

13. "AI coding is making C surprisingly viable. HVM's codebase is now 100% C [...] and I'm still in full control over it. When it grows too much, I spend the next several prompts just to polish and improve code quality. That's very important to keep it in check."
    - https://x.com/VictorTaelin/status/1971591584916393984 | 2025-09-26 | ASSERTS | human oversight of AI code

14. "program synthesis, which is a cornerstone of Symbolic AI - a failed idea, but with a strong feeling of "I can fix it"." [...] "I think many (in special, these in deep learning) will be caught totally off guard by how much we can accomplish with pure symbolic search"
    - https://x.com/VictorTaelin/status/1985423273304473788 | 2025-11-03 | PREDICTS | symbolic search

15. "The coolest feature of Bend2 is that it is built from scratch around the idea that we, humans, will stop maintaining codebases. Instead, we write specs - i.e., what we want, as *precise types* - and the AI does the coding, and then *proves that it is correct*. In other words, Bend2 is a way to use vibe coding when you can't risk having bugs at all"
    - https://x.com/VictorTaelin/status/2023405334677913720 | 2026-02-16 | PREDICTS (undated) | human role, specs

16. "currently, SupGen is still reliable for simple types. without it, the time/cost it takes for the AI to fill all sub-proofs is still too high for it to be a viable product. we're talking about whole nights to make a small refactor."
    - https://x.com/VictorTaelin/status/2029567059881857081 | 2026-03-05 | ASSERTS | cost of proofs

17. "Bend is set to be the ultimate programming language for a world where humans don't write code anymore, yet still need to maintain massive AI-generated codebases. Theorems give us the precise language we need to express the invariants that our systems must abide to, and a robust proof checker ensures the AI's don't violate these invariants." [...] "it is no mystery that models do much better on languages they're familiar with." [...] "nothing beats native training."
    - https://x.com/VictorTaelin/status/2032153722264928583 | 2026-03-12 | PREDICTS + ASSERTS | Bend thesis

18. "the AGI breakthrough is just training efficiency that's all there is to it. we have AGI already, LLMs ARE capable of learning any skill. it just takes millions of dollars to teach them a new skill/domain" [...] "we're not going to make this shit 10000x more efficient while still learning by gradient descent"
    - https://x.com/VictorTaelin/status/2048417989536420263 | 2026-04-26 | ASSERTS | AGI definition

19. "A few months ago, I was impressed Sonnet one shot a parser. Seems like we're one-shotting compilers now..."
    - https://x.com/VictorTaelin/status/2073272122508513702 | 2026-07-04 | ASSERTS | capability trend

20. "these are all *my* design choices. I didn't ask an AI "pls build a consistent proof language" and then got flattered into thinking I'm a genius." [...] "used AI to aid me materialize and double check my ideas." [...] "Fable read my termination argument, studied the QTT paper, audited the implementation, and found that inconsistency, handing me a proof of Falsehood!" [...] "as for the solution, Fable proposed a few. all bad."
    - https://x.com/VictorTaelin/status/2073406569459368226 | 2026-07-04 | ASSERTS | human/AI division of labor

21. "This doesn't mean the job is done. For example, if Lean itself is inconsistent, then this proof is moot. More likely, there could be a typo on my formalization, or a mismatch between it and the actual implementation." [...] "(The spec itself is tiny, Fable's proof is massive, but one only needs to read the spec, as Lean verified the proof.)"
    - https://x.com/VictorTaelin/status/2074190998394052926 | 2026-07-06 | ASSERTS | trust without reading; spec gap

22. "every memory solution I tried sucks, so I rolled my own [...] db is an append-only log. compression on the spot (nap, don't sleep). nothing is ever deleted, memory context is constant-sized, details fade with age"
    - https://x.com/VictorTaelin/status/2081453432318132603 | 2026-07-26 | ASSERTS | durable agent record

23. "when you ask an LLM to audit your code, it is essentially answering: "does this code have some pattern that *looks like* a bug?"" [...] "so, a naive loop where a model audits its own code ("adversarially") and then fixes it will lead to failure. of course, as LLMs get smarter, *looks like* a bug will converge to being equivalent, in practically 100% of the cases, to finding a real bug. I think we're very close to that, and it will be interesting when the error rate is so low that these loops start working. but, as of 2026, we're not quite there yet"
    - https://x.com/VictorTaelin/status/2086158165914308837 | 2026-08-08 | ASSERTS (2026) + PREDICTS (undated, "very close") | model-as-judge

24. "the compiler and runtime are working. [...] but the code is a mess. layers upon layers of AI slop" [...] "I'm super stressed because I wish the AI would just write good code so this would be done already."
    - https://x.com/VictorTaelin/status/2086542862435377307 | 2026-08-09 | ASSERTS | AI code quality

25. "BTW both Fable 5.1 and GPT 6 failed, overnight, on a problem that I solved in 5 minutes. I want to post what happened just to document why we're not quite on AGI yet, although getting closer every day." [...] "I asked both Fable and Astra to fix it overnight. Rules: 1. Do not increase the codebase size 2. Do not cause regressions in any benchmarks Both failed."
    - https://x.com/VictorTaelin/status/2096273196412498057 | 2026-09-05 | ASSERTS | AGI status, limits as rules
    - Note: the rest of this post is marked "(everything below is written by Fable)"; it is not counted as his words.

26. "when evaluating a model for work, specially after shooting my own feet so many times, I learned to care less about about the greatest thing a model can do, and more about the most horrible thing it can do."
    - https://x.com/VictorTaelin/status/2096982260519981142 | 2026-09-07 | ASSERTS | failure tails

27. "I believe that formal proofs will be a fundamental part of the alignment problem solution, simply because they provide an ambiguity-free language for humans to communicate their desires to the AI's building the world around us."
    - https://x.com/VictorTaelin/status/2097787687377789135 | 2026-09-09 | PREDICTS (undated) | intent, alignment

28. "no matter how much you prompt it, the AI will never implement a game where you can step on the flag. [...] to commit the code, the AI must *prove* the flag is untouchable." [...] "writing proofs consume AI time, which is plenty. bugs consume human time, which is scarce. so, proofs will only get more popular over time. in the same way proofs can be used to prevent AI's from breaking a Bend app next week, I think they will also be used, in the near future, to prevent hacks, or nukes from being launched, or bioweapons from being designed."
    - https://x.com/VictorTaelin/status/2097792428988317957 | 2026-09-09 | ASSERTS + PREDICTS ("near future", undated) | proofs as gate; cost asymmetry

29. "SupGen is not part of Bend2 nor of this launch"
    - https://x.com/VictorTaelin/status/2098996831287906811 | 2026-09-13 | ASSERTS | SupGen status

30. "You can describe it as "the language design I honestly consider to be the best possible for a post-AGI economy"." [...] "In a post-AGI economy, humans will eventually stop writing and reading code, but we still need a precise language to communicate our intents to the AI's maintaining our codebases. Bend is that language." [...] "Bugs are expected mostly in the compiler, which, unlike the trusted proof kernel (which is very stable already), has a LOT of AI slop."
    - https://x.com/VictorTaelin/status/2100374221671051472 | 2026-09-17 | PREDICTS (undated, "eventually") + ASSERTS | human role post-AGI

31. "there is still WAY more AI slop than I am comfortable with. [...] But the critical parts (like the kernel) are deeply human audited, and the rest will be soon."
    - https://x.com/VictorTaelin/status/2100683404408676377 | 2026-09-17 | ASSERTS | trusted core

32. "these 1.7m lines are mostly tests the kernel itself is 4k lines long, and was carefully designed by me."
    - https://x.com/VictorTaelin/status/2100751504269324343 | 2026-09-18 | ASSERTS | trusted core size

33. "today models are already incredibly capable, and they're smart enough to build infinitely complex software, but mistakes accumulate, and it reaches a level of tech debt where progress stalls. if there only was some magic way to tell the agent "hey, this is wrong, try again" until no bugs are left, then, there would be no limits to the complexity of software that AI can build that's what Bend does!! sure, it takes more time (and tokens) to solve the same problem, but that's exactly because writing correct code takes time! Bend refuses any incorrect output"
    - https://x.com/VictorTaelin/status/2101368242920972520 | 2026-09-19 | ASSERTS + PREDICTS (conditional) | retry until checked; token cost

34. "now, before you call me a paid shill, remember Anthropic is actively training on my domain."
    - https://x.com/VictorTaelin/status/2102470976264983016 | 2026-09-22 | ASSERTS | model familiarity

35. "- Bend's proof kernel, not just its "theory", is proven correct. - A proof in Bend is now a trustworthy mathematical proof." [...] "Unsafe and FFI aren't / won't be covered. This is about proofs, not the compiler, which is still uncomfortably AI-sloppy, and has bugs."
    - https://x.com/VictorTaelin/status/2104240438127288652 | 2026-09-27 | ASSERTS | scope of proofs

36. "we will heavily use AI inference, guarded by Bend's LAWS, to grow our own ecosystem" [...] "It is a language evolved by AI, secured by math. That's Bend's thesis." [...] "If it doesn't, then that means the entire thesis behind Bend itself wasn't that good to begin with, and the language thereby deserves to die anyway."
    - https://x.com/VictorTaelin/status/2104949395770712276 | 2026-09-29 | PREDICTS + falsifier he states | Bend thesis

37. "a harness that replaces the chat by optmem. i.e., it IS the chat history, rather than an active tool. now I can forever talk to a single unified manager agent, which knows all my life, and has no tools other than spawn"
    - https://x.com/VictorTaelin/status/2105182389961908544 | 2026-09-30 | ASSERTS | harness design

38. "My goal is that, very soon, Bend will start writing itself, with agents and laws, improving at an unprecedented rate. [...] And this will happen mostly autonomously, with us creating only laws." [...] "One "small problem" we must address is how agents can write not just correct code, but FAST code. My plan is to have a formalized model of CUDA in Bend, so that agents can actually prove statements about the performance of the executables." [...] "That should happen around December or so."
    - https://x.com/VictorTaelin/status/2108868998876033468 | 2026-10-10 | PREDICTS (around 2026-12) | self-improvement under laws

39. "we'll formally model CUDA in Bend, and then set a /goal to AutoResearch a certified compiler that minimizes the amount of parallel steps the compiled program takes, with massive amounts of compute in it it is going to be marvelous (or fail miserably, for reasons beyond me)"
    - https://x.com/VictorTaelin/status/2111141638202683531 | 2026-10-16 | PREDICTS | goal-driven agent run

40. "in my view, this is only a problem if bugs can occur. [...] with well-designed laws, though, that ceases to be a problem. so, for the better or for the worse, bend3 will be 100% AI-written. there is no going back" [...] "opus 5.5 successfully rewrote all of bend in itself, including its compiler, which is now certified, with zero bugs, and already 2x faster (!!)" [...] "we'll soon start the largest proof-driven compiler self-improvement loop in history"
    - https://x.com/VictorTaelin/status/2117986155186487779 | 2026-11-04 | ASSERTS + PREDICTS ("soon") | AI-written, law-gated code

41. "if 2x better justifies a version bump, I expect Bend4 a month after Bend3, and Bend5 two weeks after that" [...] "this assumes Fable 5.5 is great :)"
    - https://x.com/VictorTaelin/status/2117989016436113489 | 2026-11-04 | PREDICTS (Bend4 ~1 month after Bend3) | gains with model capability

42. "the most common feedback is "nobody will pay" and "big labs will eat you"" [...] "AGI is coming, who needs another shitty app?" [...] "symbolic models are way more interpretable, so if developing them increases the chance of safe AGI even a bit, that's a better use of my time" [...] "its development is nearly fully automated now, Bend3 is almost done"
    - https://x.com/VictorTaelin/status/2119102876521824572 | 2026-11-07 | PREDICTS (undated) + ASSERTS | AGI, market, symbolic AI

43. "our goal is to research a successor architecture to GPTs" [...] "Bend's development is fully automated, so it isn't like there is much else I could do with my time anyway. AI is now capable of doing most of what I do."
    - https://x.com/VictorTaelin/status/2119545744411553855 | 2026-11-08 | ASSERTS | automation of his own work

44. "In the post-AGI economy, humans will eventually stop writing and reading code, but we still need an ambiguity-free way to tell the AIs building the world around us what we want done. With laws, our intents can be much more precise than natural language. With proofs, we can verify that the AI implemented our prompts correctly." [...] "Bend takes a second at most, so an AI agent can check after every change." [...] "How can you trust code you never read? By demanding a proof. LAWS.bend is where you declare laws. From then on, no AI can ship one line that breaks them, ever."
    - https://bend-lang.com/ (higherorderco.com resolves here) | retrieved 2026-11-12 | PREDICTS (undated) + ASSERTS | Bend thesis

45. "PROBLEM: How can you **trust** AI code, without reading it? SOLUTION: By forcing your AI to write a **correctness proof**." [...] "1. Ask your AI to formalize your app's rules in `LAWS.bend`." [...] "Without `LAWS.bend`, a bug was merged. With it, the AI had to retry, until no bugs were left!" [...] "In short, `LAWS.bend` is `AGENTS.md` backed by **proof**."
    - https://github.com/bendlang/bend (README) | retrieved 2026-11-12 | ASSERTS | law workflow; who writes laws

46. "- The compiler (not kernel) is 99% AI-written and not yet fully audited. - The checker has no proof and may have bugs; `--verdict` uses a proven kernel. - Laws are proven about Bend's semantics. The backends can still differ, for example in F32 NaN. See WONTFIX. - `--verdict` checks the translated terms, the parser and translation into the kernel are not proven."
    - https://github.com/bendlang/bend#limitations (README, Limitations) | retrieved 2026-11-12 | ASSERTS | trusted base limits

47. "OptMem outlives every session, compaction, model and vendor change. Without it you do not know who you are, or what was decided and tried."
    - https://github.com/VictorTaelin/OptMem (README, prompt section) | retrieved 2026-11-12 | ASSERTS | durable record

## SECONDARY (not counted)

- https://www.doom-or-bloom.com/users/victortaelin: simulated persona answers ("proofs only guarantee the properties we actually formalize", "whether we can specify enough of what matters without moving all the ambiguity into the specification itself"). Generated text, not his words.
- https://huuush.com/en/blog/security/llm-code-audit-loop-breaks-correct-code-taelin-experiment: report on quote 23.
- https://ai.engineer/speakers/victor-taelin: speaker bio.
- Search-engine summaries of Bend 2 launch posts: replaced by fetched originals above.

## Searches that found nothing

- A dated AGI forecast from him (year or month): none. Closest: 4 (not via LLMs in 2025-2026), 23 and 25 ("as of 2026, we're not quite there yet"; "not quite on AGI yet"), 18 ("we have AGI already", efficiency-limited), 42 ("AGI is coming").
- The phrase "nobody will read code" and "AI will write all code": no post with that wording. Nearest: 15, 17, 30, 44.
- A statement on who protects the law file from the agent that writes the proof: none found. README asks the AI to write laws (45).
- A statement on budgets, cost caps or stopping rules for agent runs: none, beyond cost reports (16, 33, 39) and the rules in 25.
- Talk or interview transcripts: Alura podcast 124 (Portuguese, https://www.alura.com.br/podcast/124-criando-uma-linguagem-de-programacao-para-a-era-da-ia-com-victor-taelin-a9648) and the SupGen demo video (https://www.youtube.com/watch?v=GddkKIhDE2c) found; no transcript retrieved, no quote taken.
- higherorderco.com: resolves to bend-lang.com; no separate HOC page or paper on AI direction found. BendTT/BendRT papers (bendlang/bend/paper) not read for this file.
- Kind and HVM READMEs: not checked for AI-future statements.
- Direct x.com fetches fail (login wall); all post text comes from the fxtwitter API mirror of the same status id.
