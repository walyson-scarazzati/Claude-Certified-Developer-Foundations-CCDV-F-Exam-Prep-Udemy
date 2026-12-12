import pytest

async def block_env(input_data, tool_use_id, context):       # code under test
    if input_data["tool_input"].get("file_path", "").endswith(".env"):
        return {"hookSpecificOutput": {
            "hookEventName": input_data["hook_event_name"],
            "permissionDecision": "deny",
            "permissionDecisionReason": "Cannot modify .env files"}}
    return {}

@pytest.mark.asyncio
async def test_blocks_env():
    out = await block_env(
        {"hook_event_name": "PreToolUse", "tool_name": "Write",
         "tool_input": {"file_path": "/blabla/app/.env"}}, "id1", None)
    assert out["hookSpecificOutput"]["permissionDecision"] == "deny"