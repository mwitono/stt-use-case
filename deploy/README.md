# Deploying the website

The files in `website/` go to the **root** of the domain. Canonical URLs, the sitemap and the server card
assume `https://solusindotama.com/`.

- **Docker:** `docker compose up -d` (nginx plus the MCP server).
- **Apache / shared hosting:** copy `.htaccess` to the web root. Run `mcp_server.py` as a service; if the host
  cannot run it, delete `website/.well-known/mcp/server-card.json` so it does not advertise a dead endpoint.
- Keep the existing `blog/`, `case-studies/`, `about/` and `stt-trading/` folders on the server.
- GitHub Pages cannot set headers, negotiate Markdown or run the MCP server.
- If Cloudflare is in front, merge its managed robots.txt content signals with `website/robots.txt`.
