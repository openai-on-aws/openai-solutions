# Install OpenAI Migration Pathways

Requires a current Codex desktop app or CLI with plugin support. Python 3.10 or later runs the offline helpers and checks below; they use the standard library. Installing this plugin needs no AWS or OpenAI API credentials. Using Codex requires its normal sign-in.

Check your terminal's CLI before starting:

```bash
codex --version
codex plugin --help
```

If the plugin command is missing or the CLI rejects settings used by your desktop app, update the CLI to a compatible version. Installation commands below run in your terminal.

## Install locally

Choose **one** source. Version **0.5.0-rc.2** is the current local candidate; the GitHub instructions below apply after publication.

**Existing repository checkout** — register the repository root, not the plugin subfolder:

```bash
codex plugin marketplace add /absolute/path/to/openai-solutions
codex plugin add openai-migration-pathways@openai-solutions --json
```

**Development package** — build a separate marketplace for testing, from the plugin directory:

```bash
cd /absolute/path/to/openai-solutions/migrations/openai-migration-pathways
python3 -B scripts/package_plugin.py /absolute/path/to/new-dev-release --marketplace-name openai-solutions-dev
codex plugin marketplace add /absolute/path/to/new-dev-release
codex plugin add openai-migration-pathways@openai-solutions-dev --json
```

Use a new output path outside the plugin source; the packager refuses to overwrite an existing release.

**Extracted release ZIP** — register its extracted top-level folder:

```bash
codex plugin marketplace add /absolute/path/to/openai-migration-pathways-0.5.0-rc.2
codex plugin add openai-migration-pathways@openai-solutions --json
```

Check the ZIP hashes as described below. Keep the entire extracted folder, including `.agents`, in a stable location. The repository catalog points at `migrations/openai-migration-pathways`; the ZIP catalog points at `plugins/openai-migration-pathways`.

The marketplace name comes from `.agents/plugins/marketplace.json`, not the folder name:

| Source | Marketplace name |
| --- | --- |
| Repository checkout or official release ZIP | `openai-solutions` |
| Development package built with the command above | `openai-solutions-dev` |
| Custom package built without `--marketplace-name` | `openai-migration-pathways` |

Use the matching name after `@`. The package's top-level README also gives the correct selector. If that marketplace is already registered from another location, follow **Switch sources** below.

## Install from GitHub after publication

After the plugin and marketplace catalog have merged into `main`:

```bash
codex plugin marketplace add openai-on-aws/openai-solutions
codex plugin add openai-migration-pathways@openai-solutions --json
```

To pin a published release, use its existing tag instead:

```bash
codex plugin marketplace add openai-on-aws/openai-solutions --ref openai-migration-pathways-v0.5.0-rc.2
codex plugin add openai-migration-pathways@openai-solutions --json
```

The tag must exist. These are alternative sources; adding a second source under the same marketplace name requires switching its registration.

## Confirm installation and try it

```bash
codex plugin marketplace list --json
codex plugin list --json
```

Confirm the expected marketplace location and an installed, enabled `openai-migration-pathways` entry with the expected version. The install command's JSON also returns `installedPath`; inspect that copy when checking files. Codex caches installed plugins, so source edits alone do not verify an update.

Start a new chat and select the plugin or invoke `$openai-migration-pathways`. Restart the app if the updated plugin is not visible. You can also install from the registered source in the app's Plugins directory.

> Use $openai-migration-pathways in discovery mode. Our Azure OpenAI document assistant uses hosted file search and conversation history. We need US processing, citations and structured output. Produce a full HTML report with routes, gaps/blockers, requirement-linked AWS implementation plans, orchestration proposals and Azure-to-AWS service mappings. Do not inspect a repository, access cloud accounts or deploy resources.

For code assessment, supply an authorized repository or local checkout and request source and target architecture diagrams. State scope restrictions and whether read-only cloud inventory is permitted. Use synthetic inputs for initial testing.

## Verify package contents

The ZIP has a sibling `.zip.sha256` file. With both files in the current directory, on macOS run:

```bash
shasum -a 256 -c openai-migration-pathways-0.5.0-rc.2.zip.sha256
```

On Linux, use `sha256sum -c` instead. Extract only after the checksum passes. From the extracted top-level folder, check its files with `shasum -a 256 -c CHECKSUMS.sha256` (or `sha256sum -c CHECKSUMS.sha256`).

Then run these checks from the **plugin directory**: `migrations/openai-migration-pathways` in a checkout, or `plugins/openai-migration-pathways` in an extracted package:

```bash
python3 -B -m unittest discover -s scripts -p 'test_*.py'
python3 -B scripts/export_catalog.py --check
python3 -B scripts/verify_report.py examples/gap-plans-report --historical
python3 -B scripts/verify_report.py examples/discovery-report --historical
python3 -B scripts/verify_plugin.py
```

For a repository checkout, also run `python3 -B scripts/verify_plugin.py --repository-root ../..` to validate its marketplace entry. Do not use that repository option for the ZIP's different layout.

Historical replay checks each bundled example at its saved evidence date. Omit `--historical` for current customer assessments; changed freshness results require reviewed evidence updates. Passing offline checks does not establish live model access or application behavior.

## Update, switch sources or remove

Preserve the previous release for rollback. Use the marketplace name from your installation; the commands here use `openai-solutions`.

**Update a Git marketplace on its existing branch or tag:**

```bash
codex plugin marketplace upgrade openai-solutions
codex plugin add openai-migration-pathways@openai-solutions --json
```

`upgrade` refreshes Git sources only. A pinned tag stays pinned; it does not advance to the next release.

**Refresh a local checkout or package:** after updating the registered source, rerun `codex plugin add openai-migration-pathways@openai-solutions --json`. For development packages, rebuild into a new folder and switch the registration to it. Do not rewrite a released archive.

**Switch sources** — when changing a local folder, changing a Git ref, or switching between Git and local installation:

```bash
codex plugin marketplace remove openai-solutions
codex plugin marketplace add /absolute/path/to/new-marketplace-root
codex plugin add openai-migration-pathways@openai-solutions --json
```

For a Git release, replace the middle command with `codex plugin marketplace add openai-on-aws/openai-solutions --ref <existing-release-tag>`. Removing the marketplace registration is separate from uninstalling its plugins. For rollback, use the previous reviewed source and reinstall. After any update, confirm the installed version/files and start a new chat.

**Uninstall the plugin:**

```bash
codex plugin remove openai-migration-pathways@openai-solutions
```

You can also disable or uninstall it in the app's Plugins directory. Remove its marketplace registration separately if no longer needed. Installation creates no AWS resources.

Maintainers should use an isolated Codex home for installation smoke tests. See [official installation guidance](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli) and [the publication workflow](docs/publishing.md).
