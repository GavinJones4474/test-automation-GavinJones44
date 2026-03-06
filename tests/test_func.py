"""
An example set of unit tests which confirm that the main handler (the
callable function) returns 200 OK for a simple HTTP GET.
"""
import pytest
from function import new


@pytest.mark.asyncio
async def test_function_handle():
    f = new()  # Instantiate Function to Test

    sent_ok = False
    sent_headers = False
    sent_body = False

    scope = {
        'type': 'http',
        'method': 'POST',
        'headers': {
            b'content-type': b'application/json',
        }
    }

    async def receive():
        return {
            'type': 'http.request',
            'body': b'{"values": ["1", "2", "3", "4"]}',
            'more_body': False,
        }


    # Mock Send
    messages = []
    async def send(message):
        messages.append(message)

    # Invoke the Function
    await f.handle(scope, receive, send)

    # Assert send was called
    assert len(messages) == 2, "Expected exactly 2 messages sent"

    assert messages[0]['type'] == 'http.response.start', "First message should be response start"
    assert messages[0]['status'] == 200, "Function did not send a 200 OK"

    assert messages[1]['type'] == 'http.response.body', "Second message should be response body"

    import json
    body = json.loads(messages[1]['body'])
    assert body['sum'] == 10, f"Expected sum of 10, got {body['sum']}"