from pathlib import Path
import sys
import unittest

try:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client
except ImportError:
    ClientSession = None


@unittest.skipIf(ClientSession is None, "install requirements-mcp.txt")
class TestMCP(unittest.IsolatedAsyncioTestCase):
    async def test_client(self):
        script = Path(__file__).resolve().parents[1] / "rattle-pkg"
        params = StdioServerParameters(command=sys.executable, args=[str(script), "mcp"])
        async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as session:
                await session.initialize()
                listing = await session.list_tools()
                calls = {"rattle_search": {"kind": "library"}, "rattle_info": {"name": "adler2"},
                         "rattle_skill": {"name": "url"}, "rattle_plan": {"names": ["url"]}}
                self.assertEqual({t.name for t in listing.tools}, set(calls))
                for tool in listing.tools:
                    self.assertTrue(tool.annotations.readOnlyHint)
                    result = await session.call_tool(tool.name, calls[tool.name])
                    self.assertFalse(result.isError, result.content)
                    self.assertTrue(result.structuredContent)
                bad = await session.call_tool("rattle_plan", {"names": ["../unknown"]})
                self.assertTrue(bad.isError)
