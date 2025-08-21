# Part I
## Marqo DB
install image
```
docker pull marqoai/marqo:latest
```

run docker
```
docker run --name marqo -it -p 8882:8882 marqoai/marqo:latest
```

## Create API

# Part II
## MCP-server
install astral's uv package manager
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

initialize python project
```
uv init mcp-monorepo
cd mcp-monorepo
```

install mcp library and create virtual environment
```
uv add "mcp[cli]"
source .venv/bin/activate
```

install marqo library
```
uv add marqo
```

create python file
```
touch server.py
```

run mcp server
```
python3 server.py
```

run inspector
```
npx @modelcontextprotocol/inspector
```