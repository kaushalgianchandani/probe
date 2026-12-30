# Install PROBE

For agents installing a personal copy at the user’s request.

1. Check access to [the repository](https://github.com/kaushalgianchandani/probe) using existing credentials. If access fails, ask the user to authenticate through their Git client. Never request a token in chat.
2. Choose the agent’s personal skills directory. Use `~/.agents/skills/probe` for Codex or `~/.claude/skills/probe` for Claude Code. For other agents, check their documented location. If skills are unsupported, offer to read [SKILL.md](SKILL.md) directly.
3. Stop if the destination exists, including a symlink. Report its location and ask before updating it. Leave the model checkout and project instructions untouched.
4. Clone the full repository into the chosen location. For a requested release, verify the tag first and clone with `--branch TAG`. If the tag is missing, stop. Otherwise use the default branch for the latest development version.

```sh
# Codex example
git clone https://github.com/kaushalgianchandani/probe.git ~/.agents/skills/probe
```

   A tagged installation stays on that snapshot. To reproduce a campaign, record the tag and commit hash in the model’s performance log.

5. Inspect `SKILL.md`, its linked resources and the optional scripts before use. No setup script is required. Check that the references, templates, scripts and assets are readable. Preserve `agents/openai.yaml` for Codex.
6. Report the installed path and revision. Explain how to start a read-only audit with `$probe` in Codex or `/probe` in Claude Code. If the skill is missing, restart the agent and check again. Distinguish files installed from agent discovery verified. Wait for explicit invocation before auditing a model.
