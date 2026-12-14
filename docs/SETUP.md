# Setup Guide

1. **Install Blender** from blender.org and open `scenes/film_new.blend`.
2. **Install the MCP addon** (Edit → Preferences → Add-ons → Install) and enable it. In the 3D View sidebar (N), open the addon tab and click *Connect*.
3. **Get a free API key** at https://build.nvidia.com/ and copy `.env.example` to `.env`.
4. **Test the API**: `export $(cat .env | xargs) && python scripts/test_nvidia_api.py`
5. **Configure your MCP client** using `mcp/mcp.config.example.json`, with an OpenAI-compatible client pointed at `NVIDIA_BASE_URL`.
6. **Prompt away**, e.g. "Add a camera orbiting the main character over 120 frames."

## Rendering

`blender -b scenes/film_new.blend -P scripts/render.py -- renders/frame_`

## Troubleshooting

- *Connection refused*: make sure the addon shows "Connected" and the port isn't blocked.
- *401 from NVIDIA*: regenerate the key. *404 model*: recheck `NVIDIA_MODEL`.
