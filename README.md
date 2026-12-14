# Blender MCP Film

An animated short film built in [Blender](https://www.blender.org/), driven by an AI assistant through the
[Model Context Protocol (MCP)](https://modelcontextprotocol.io/) and a free LLM API (NVIDIA Nemotron via
[build.nvidia.com](https://build.nvidia.com/)).

> **Status:** early development. The main scene lives in [`scenes/film_new.blend`](scenes/film_new.blend).

## How it works

```
 You (prompt) ──► LLM (NVIDIA Nemotron, free API) ──► MCP client ──► Blender MCP server ──► Blender (addon)
                                                                                         └─► scenes/film_new.blend
```

1. The LLM receives your instructions.
2. It calls MCP tools (create objects, set materials, animate, render).
3. The Blender addon executes those commands inside the open scene.

## Requirements

- Blender 4.0+ (tested with the version that saved the included `.blend`)
- Python 3.10+ and [`uv`](https://docs.astral.sh/uv/)
- A free NVIDIA API key from <https://build.nvidia.com/>
- A Blender MCP server/addon (e.g. [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp))

## Quick start

```bash
git clone https://github.com/<your-username>/blender-mcp-film.git
cd blender-mcp-film
cp .env.example .env        # then paste your NVIDIA_API_KEY
```

1. Open `scenes/film_new.blend` in Blender.
2. Install and enable the Blender MCP addon, then click **Connect** in the sidebar.
3. Point your MCP client at the server (see [`mcp/mcp.config.example.json`](mcp/mcp.config.example.json)).
4. Use the NVIDIA endpoint (OpenAI-compatible): `https://integrate.api.nvidia.com/v1`.
   Set `NVIDIA_MODEL` in `.env` to the Nemotron model ID shown on build.nvidia.com.

Full walkthrough: [docs/SETUP.md](docs/SETUP.md).

## Repository layout

| Path | Contents |
|------|----------|
| `scenes/` | Blender source files |
| `mcp/` | MCP client/server configuration examples |
| `scripts/` | Helper scripts (render, test connection) |
| `renders/` | Output frames/videos (git-ignored except `.gitkeep`) |
| `docs/` | Setup and usage guides |

## Roadmap

- [ ] Storyboard and shot list
- [ ] Character and environment assets
- [ ] Animation passes driven via MCP
- [ ] Lighting and render settings
- [ ] Final render and release

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Issues and pull requests are welcome.

## License

Code and docs: [MIT](LICENSE). Blender scene/assets: see [ASSETS_LICENSE.md](ASSETS_LICENSE.md).

## Disclaimer

This is an independent community project. It is not affiliated with, endorsed by, or sponsored by the
Blender Foundation, NVIDIA, or Anthropic. Product names are trademarks of their respective owners.
