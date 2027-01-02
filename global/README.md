# Global Codex setup

[AGENTS.md](AGENTS.md) sets the shared rules. The [agents/](agents/) directory
holds 14 personal profiles, one TOML per role. Cloning this archive does not
install them. The [repository instructions](../AGENTS.md) govern toolkit work
and are not the file to install globally.

The coordinator handles small tasks directly. For substantial work, it selects
the smallest team that improves coverage, speed or independent review. A solo
request takes priority. Delegation never grants permission to push or deploy.

## Required specialists

The [mandatory triggers](AGENTS.md#mandatory-specialist-triggers) apply to
substantial planning as well as production. Small fixes and explicit solo
requests remain exceptions.

- Complex films: `cinematic_director` handles staging and timing, while a
  separate `art_director` reviews fidelity and continuity.
- 3D games: `3d_artist` handles asset creation and integration. Include an
  independent `art_director` when assessing visual quality or readability.
- New or substantially redesigned end-to-end flows: `uiux_designer` reviews
  the design independently. QA does not replace that review.

## Roles

| Product and research | When to use |
| --- | --- |
| [researcher](agents/researcher.toml) | Check changing facts and reconcile conflicting sources. |
| [product_manager](agents/product_manager.toml) | Define scope, priorities, business rules and acceptance criteria. |

| Design and production | When to use |
| --- | --- |
| [uiux_designer](agents/uiux_designer.toml) | Design screens, interactions and user flows. |
| [art_director](agents/art_director.toml) | Set visual direction or independently compare work with approved artwork. |
| [cinematic_director](agents/cinematic_director.toml) | Plan shots and review staging, performance, camera moves and pacing. |
| [3d_artist](agents/3d_artist.toml) | Build models, materials, rigs and lighting; verify the exported result. |

| Engineering | When to use |
| --- | --- |
| [architect](agents/architect.toml) | Define system boundaries, dependencies and API contracts. |
| [frontend_dev](agents/frontend_dev.toml) | Implement interfaces and client behavior. |
| [backend_dev](agents/backend_dev.toml) | Implement APIs, persistence and access controls. |
| [security_engineer](agents/security_engineer.toml) | Review permissions, data isolation and secret handling defensively. |

| Verification and delivery | When to use |
| --- | --- |
| [qa_engineer](agents/qa_engineer.toml) | Reproduce failures and check user journeys, edge cases and regressions. |
| [code_reviewer](agents/code_reviewer.toml) | Independently inspect a change for defects and missing tests. |
| [technical_writer](agents/technical_writer.toml) | Write and verify guides, API docs, runbooks and handoffs. |
| [release_manager](agents/release_manager.toml) | Check release readiness and track the intended revision through CI and deployment. |

For example, on a complex film shot, the cinematic director can plan the
action while the 3D artist builds the scene. Before scaling production, a
separate art director who did not create the work reviews the rendered result.

## Install or update

1. Review [AGENTS.md](AGENTS.md) for machine-specific paths, preferences and
   permissions. Merge the rules you want into `~/.codex/AGENTS.md`. For automatic
   routing, keep **Automatic subagent use in this chat**, **Mandatory specialist
   triggers** and **Named subagent profiles** together. Align the role list with
   the profiles you install.
2. Compare existing files before updating. From the repository root on macOS
   or Linux, these commands add only missing profiles:

   ```sh
   mkdir -p ~/.codex/agents
   cp -n global/agents/*.toml ~/.codex/agents/
   ```

   Merge changes to existing profiles manually. Keep TOMLs directly under
   `~/.codex/agents/`, not under a skill's metadata folder.
3. Check the [skill installation guide](../docs/INSTALLATION.md) for workflows
   referenced by the profiles. System skills such as `openai-docs` are not bundled.
4. In a new session, check the role selector and try a bounded read-only task.
   Ask for the profile used, skills applied and evidence. If a generic worker
   reads a TOML, report that as a fallback, not proof of native role selection.
