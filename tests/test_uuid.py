import os
import sysconfig
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch

import anyio
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

from mcp_uuid.main import MAX_BATCH_SIZE, action_uuid, action_uuid_batch


class GenerationTests(unittest.TestCase):
    def test_single_uuid_uses_the_standard_generator(self):
        expected = uuid.UUID("8df6a66c-71a2-4d2f-94dc-be9fe8523b41")
        with patch("mcp_uuid.main.uuid.uuid4", return_value=expected) as generator:
            self.assertEqual(action_uuid(), str(expected))
        generator.assert_called_once_with()

    def test_batch_generates_values_in_order(self):
        expected = [uuid.UUID(int=i, version=4) for i in range(MAX_BATCH_SIZE)]
        with patch("mcp_uuid.main.uuid.uuid4", side_effect=expected) as generator:
            self.assertEqual(
                action_uuid_batch(MAX_BATCH_SIZE), list(map(str, expected))
            )
        self.assertEqual(generator.call_count, MAX_BATCH_SIZE)

    def test_bad_batch_counts_do_not_generate_values(self):
        with patch("mcp_uuid.main.uuid.uuid4") as generator:
            for count in (0, -1, MAX_BATCH_SIZE + 1, True, 1.0, "1", None):
                with (
                    self.subTest(count=count),
                    self.assertRaisesRegex(ValueError, "count must be an integer"),
                ):
                    action_uuid_batch(count)
        generator.assert_not_called()


class StdioTests(unittest.TestCase):
    def assert_uuid_v4(self, value: str):
        parsed = uuid.UUID(value)
        self.assertEqual(parsed.version, 4)
        self.assertEqual(parsed.variant, uuid.RFC_4122)
        self.assertEqual(str(parsed), value)

    def test_installed_server_tools_over_stdio(self):
        anyio.run(self.exercise_server)

    async def exercise_server(self):
        scripts = Path(sysconfig.get_path("scripts"))
        executable = scripts / ("mcp-uuid.exe" if os.name == "nt" else "mcp-uuid")
        self.assertTrue(
            executable.is_file(), "Install the package before running tests."
        )
        parameters = StdioServerParameters(
            command=str(executable), env={"PYTHONDONTWRITEBYTECODE": "1"}
        )

        with anyio.fail_after(20):
            async with (
                stdio_client(parameters) as (read, write),
                ClientSession(read, write) as client,
            ):
                initialized = await client.initialize()
                self.assertEqual(initialized.server_info.name, "mcp-uuid")

                tools = {tool.name: tool for tool in (await client.list_tools()).tools}
                single_tool = tools["action_uuid"]
                self.assertEqual(single_tool.input_schema["properties"], {})
                self.assertTrue(single_tool.description)
                batch_schema = tools["action_uuid_batch"].input_schema
                self.assertIn("count", batch_schema["required"])
                count_schema = batch_schema["properties"]["count"]
                self.assertEqual(count_schema["type"], "integer")
                self.assertEqual(count_schema["minimum"], 1)
                self.assertEqual(count_schema["maximum"], MAX_BATCH_SIZE)

                single = await client.call_tool("action_uuid", {})
                self.assertFalse(single.is_error)
                self.assertEqual(len(single.content), 1)
                value = single.content[0].text
                self.assert_uuid_v4(value)
                self.assertEqual(single.structured_content, {"result": value})

                for count in (1, 3, MAX_BATCH_SIZE):
                    with self.subTest(count=count):
                        batch = await client.call_tool(
                            "action_uuid_batch", {"count": count}
                        )
                        self.assertFalse(batch.is_error)
                        values = batch.structured_content["result"]
                        self.assertEqual(len(values), count)
                        for value in values:
                            self.assert_uuid_v4(value)

                for arguments in (
                    {},
                    {"count": 0},
                    {"count": MAX_BATCH_SIZE + 1},
                    {"count": True},
                    {"count": 1.0},
                    {"count": "2"},
                    {"count": None},
                ):
                    with self.subTest(arguments=arguments):
                        invalid = await client.call_tool("action_uuid_batch", arguments)
                        self.assertTrue(invalid.is_error)

                self.assertFalse((await client.call_tool("action_uuid", {})).is_error)
