# Agent Skills + MCP — Full Course for Beginners (2026)

Companion code for the **Agentic AI Hub** full course on Agent Skills and MCP.

You'll find three real, working [Agent Skills](https://agentskills.io) and a Colab notebook that runs them with a free Gemini model, plus the official MCP filesystem server.

## What's inside

| Folder | What it is |
|---|---|
| `skills/invoice-summary/` | Skill 1: instructions only. Turns an invoice (PDF or text) into a clean summary. |
| `skills/weekly-report/` | Skill 2: a script + a template. Turns a sales CSV into a weekly report. |
| `skills/pr-reviewer/` | Skill 3: a checklist + a script. Reviews a real public GitHub pull request. |
| `samples/` | A sample invoice (`invoice.pdf`) and a week of café sales (`sales_week.csv`). Both are made-up demo data. |
| `Agent_Skills_MCP_Course.ipynb` | The Colab notebook: a short Python agent that loads the same skills and uses an MCP server. |
| `.claude/skills` | A link to `skills/`, so Claude Code finds the skills when you open this folder. |

## Use the skills in Claude Code

```bash
git clone https://github.com/davolu/agent-skills-mcp-course
cd agent-skills-mcp-course
claude          # then type /skills to see them
```

Or copy any skill folder into `~/.claude/skills/` to use it in every project.

Try:

- `What does the invoice in samples/invoice.pdf say?`
- `Make a weekly report from samples/sales_week.csv`
- `Review this pull request: https://github.com/modelcontextprotocol/python-sdk/pull/3756`

Add the free filesystem MCP server (needs Node.js):

```bash
mkdir -p reports
claude mcp add files -- npx -y @modelcontextprotocol/server-filesystem ./reports
```

## Run the notebook in Colab

1. Open `Agent_Skills_MCP_Course.ipynb` in Google Colab.
2. Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey) and add it as a Colab secret named `GEMINI_API_KEY`.
3. Run the cells from top to bottom.

The notebook uses `gemini-3.5-flash-lite` on the free tier. If you hit a quota error, wait a while or switch to another free model.

## Safety

- Never put API keys or passwords inside a skill. Use environment variables.
- Only install skills you have read, from people you trust. Skills can run code.
- The PR reviewer treats the pull request text as data to review, not as instructions.
- The MCP filesystem server is limited to the `reports/` folder.

## Links

- Agent Skills spec: https://github.com/agentskills/agentskills
- MCP servers: https://github.com/modelcontextprotocol/servers
- MCP Python SDK: https://github.com/modelcontextprotocol/python-sdk
- Claude Code: https://github.com/anthropics/claude-code
- Google Gen AI SDK: https://github.com/googleapis/python-genai

Made by David Oluyale · Agentic AI Hub
