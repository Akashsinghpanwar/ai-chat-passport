# AI Chat Passport 🛂
**Change AI. Keep your work.**

You spent 100 messages planning a project in one AI, hit a limit, and need to switch. Don't start over. Create one editable, selective handoff, review it locally, then paste the selected context into another AI chat.

[**Try AI Chat Passport live — no sign-in**](https://akashsinghpanwar.github.io/ai-chat-passport/) · [Agent Skill](skills/ai-chat-passport/SKILL.md)

## Try it in three steps
1. Open the [live demo](https://akashsinghpanwar.github.io/ai-chat-passport/), download the standalone `docs/index.html` to use offline, or use the [extraction prompt](src/extraction-prompt.txt) directly in your old conversation. If you prefer, select **Build my own passport (no JSON)** and type your project goal and notes. No AI is needed to build a manual passport.
2. Paste the resulting JSON into the passport, review entries, correct eligible wording or category if needed, and choose what travels. You can also open a local JSON file. Superseded decisions and private/flagged rows are blocked by default.
3. Copy the resume prompt or download its Markdown file. Paste it into a new ChatGPT, Claude, Gemini, or other AI conversation. Read its resume summary and optionally check the returned IDs. For a deeper check, open **See what the new AI understood**, ask it to restate your selected items in simple ITEM lines, and compare its reply side by side. Older JSON receipts also work. If the AI omits its assumption declaration, the tool shows a partial receipt rather than silently treating it as none. Mark anything wrong and copy a correction prompt.

**Save a reusable passport:** after reviewing, choose **Save selected passport (.json)**. Open that file later with **Open JSON file** and select what you still want to share. The file includes only your selected item text, labels and project name, not original supporting quotes or blocked rows. A new import requires fresh review; it is not a verified archive of source evidence. Store it securely.

The tool is not connected to any AI account. Use your current AI to extract context; no additional API key, browser-extension privileges, backend, or account required. The UI can be used offline. Providers may process what you explicitly paste into them. Example data is fictional.

### No JSON? Build it yourself
Open the manual builder, add a project name and goal, then enter one current decision, constraint, next step or open question per line. Create the review, select what should travel, and copy the resume prompt. The same privacy warnings apply; no entry is selected automatically. Changing notes invalidates the previous export until you review again.

### Example: YouTube creator
You're editing a cooking Short in one AI, but switch to another for the shot list. Try the YouTube example in the demo: the 45-second format, latest caption decision, ingredient constraints, next step and missing footage travel together. A superseded voiceover idea and contact details stay behind. No model account connection or extension required.

## What travels?
- The goal, current decisions, constraints, next step, and open questions.
- Clear distinction between user statements, assistant claims, and uncertainty.
- Missing artifact references (files themselves must be reattached).
- Only explicitly selected item text; supporting quotations never appear in the exported passport.

What doesn't travel: unselected items, flagged entries, superseded choices, private entries, raw evidence, unrelated chats.

**Limitations:** The source AI can omit context, mark an obsolete choice as current or mislabel who said it. Selecting suggested items is not confirmation; review each item first. Use **Correct wording** to fix a candidate and **Add a missing fact** to add your own confirmed wording without rebuilding the passport. Newly added or corrected items start unselected. A selection checklist highlights absent goal, decision, constraint and next-step categories without inventing missing facts. Exact known extraction-template placeholders are blocked; the manual builder is available if the source AI returns no usable project. No automatic fact verification or guarantee of redaction. Check the final output; a sensitive value can evade pattern detection. An ID acknowledgement is a receipt checklist, not a comprehension score. The optional side-by-side review lets you spot incorrect restatements, missing IDs and reported assumptions; it cannot detect every unstated assumption or automatically verify accuracy. Corrections contain only your selected original wording, never the receiving AI’s untrusted text. No native chat integration or automatic migration.

## Agent Skill
Copy `skills/ai-chat-passport/` into your agent's documented skills directory. Ask “Create an AI Chat Passport for this project” or “Resume this project from a passport”. The skill follows the open [Agent Skills standard](https://agentskills.io/specification). Plain chat AIs can use the same extraction and resume prompts without installing a skill.

## Development
```sh
npm test
npm run build
```
No npm dependencies. `docs/index.html` is the self-contained build. See [portfolio sample](examples/website-project.json) and [YouTube sample](examples/youtube-project.json). The local browser can be used with the supplied example independently of any model.

Early alpha v0.1.0. [MIT license](LICENSE). AI-assisted development. No verified cross-model accuracy claim.
