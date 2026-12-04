import unittest
from unittest.mock import patch

from engine import automation_adapter as adapter


class _Injector:
    def __init__(self):
        self.units = []

    def begin_task(self, messages, state):
        state["boundary_trace"].append({
            "index": 0, "hook": "task_start", "service": None, "endpoint": None,
            "tool": None, "step": 0, "arguments": None, "raw": None,
        })
        return messages


class AdapterTests(unittest.IsolatedAsyncioTestCase):
    async def test_setup_state_keeps_task_start_text_before_tool_discovery(self):
        env = object.__new__(adapter.ScopedAutomationEnv)
        env.injector = _Injector()
        env.knowledge_treatment = None
        env.execution_guard = lambda: None
        calls = []

        async def extensions(event, state, value):
            calls.append(event["hook"])
            if event["hook"] == "task_start":
                return {**value, "text": "TASK INJECTION"}
            if event["hook"] == "tool_discovery":
                return {**value, "text": "TOOL DISCOVERY"}
            return value

        async def base_setup(self, state, **kwargs):
            state.update({
                "info": {"task_name": "demo"},
                "prompt": [{"role": "user", "content": "hello"}],
                "trajectory": [],
            })
            return state

        env.extensions = extensions
        with patch.object(adapter.AutomationBenchEnv, "setup_state", new=base_setup):
            state = await env.setup_state({})

        self.assertEqual(calls, ["task_start", "tool_discovery"])
        self.assertEqual([m.role for m in state["prompt"]], ["system", "system", "user"])
        self.assertEqual(state["prompt"][0].content, "TOOL DISCOVERY")
        self.assertEqual(state["prompt"][1].content, "TASK INJECTION")
        self.assertEqual(state["prompt"][2].content, "hello")

    async def test_env_response_records_candidate_and_host_errors(self):
        for error, expected in (
            (adapter.CandidateError("unit", "E", "boom"), "candidate_error"),
            (adapter.HostError("boom"), "host_error"),
        ):
            env = object.__new__(adapter.ScopedAutomationEnv)
            env.execution_guard = lambda: None
            state = {"termination_status": "completed"}

            async def failing(self, messages, state, **kwargs):
                raise error

            with self.subTest(expected=expected):
                with patch.object(adapter.AutomationBenchEnv, "env_response", new=failing):
                    with self.assertRaises(adapter.ToolError) as raised:
                        await env.env_response([], state)
                self.assertEqual(state["termination_status"], expected)
                self.assertIs(raised.exception.__cause__, error)


if __name__ == "__main__":
    unittest.main()
