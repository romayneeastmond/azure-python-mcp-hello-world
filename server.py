from fastmcp import FastMCP
import sys

arguments = sys.argv[1:]

mcp = FastMCP("Hello World MCP Server", stateless_http=True)

@mcp.tool()
def hello_world():
    return "Hello World from tool"

if __name__ == "__main__":
    if "stdio" in arguments:
        mcp.run()
    else:
        mcp.run(transport="http", host="0.0.0.0", port=8000)