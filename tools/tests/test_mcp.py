from pathlib import Path
import sys
from tempfile import TemporaryDirectory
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
        cache = TemporaryDirectory()
        self.addCleanup(cache.cleanup)
        params = StdioServerParameters(command=sys.executable, args=[str(script), "mcp"],
                                       env={"XDG_CACHE_HOME": cache.name})
        async with stdio_client(params) as (reader, writer):
            async with ClientSession(reader, writer) as session:
                await session.initialize()
                listing = await session.list_tools()
                calls = {"rattle_metadata": {"names": ["adler2"]}, "rattle_search": {"kind": "library"}, "rattle_info": {"name": "adler2"},
                         "rattle_skill": {"name": "url"}, "rattle_plan": {"names": ["url"]}}
                self.assertEqual({t.name for t in listing.tools}, set(calls))
                for tool in listing.tools:
                    self.assertTrue(tool.annotations.readOnlyHint)
                    result = await session.call_tool(tool.name, calls[tool.name])
                    self.assertFalse(result.isError, result.content)
                    self.assertTrue(result.structuredContent)
                    if tool.name == "rattle_metadata":
                        data = result.structuredContent
                        self.assertEqual(data["format_version"], 1)
                        row, = data["packages"]
                        self.assertEqual(row["label"], "@adler2_rattle//adler2:adler2")
                        self.assertIn(row["revision"], row["evidence"])
                        self.assertNotIn("root", data)
                for names in ([], ["url"] * 21, ["../invalid"]):
                    result = await session.call_tool("rattle_metadata", {"names": names})
                    self.assertTrue(result.isError)
                bad = await session.call_tool("rattle_plan", {"names": ["../unknown"]})
                self.assertTrue(bad.isError)
