# Guardian MCP Server

MCP server that exposes the Guardian global risk monitoring API as tools for AI agents.

## Tools

- guardian_status - Check API service status
- guardian_earthquakes - Recent earthquakes (USGS)
- guardian_volcanoes - Volcanic activity alerts (USGS)
- guardian_space_weather - Space weather (NOAA/SWPC)
- guardian_asteroids - Near-Earth asteroids (NASA CNEOS)
- guardian_tsunami - Active tsunami warnings (NOAA)
- guardian_briefing - Latest global risk briefing (Markdown)

## Install

pip install guardian-mcp

## Usage

Add to your MCP client configuration:

    {
      "mcpServers": {
        "guardian": {
          "command": "guardian-mcp"
        }
      }
    }

## API

Free, no signup:
    curl https://included-convertible-incidents-wilson.trycloudflare.com/earthquakes

## License

MIT
