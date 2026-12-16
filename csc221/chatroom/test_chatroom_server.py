from unittest.mock import Mock, patch, call

import pytest

import chatroom_server


@pytest.fixture(autouse=True)
def reset_clients():
    """Reset connected clients before and after each test."""
    with chatroom_server.clients_lock:
        chatroom_server.clients.clear()

    yield

    with chatroom_server.clients_lock:
        chatroom_server.clients.clear()

@pytest.fixture
def mock_clients():
    """Create mock client sockets."""
    client1 = Mock()
    client2 = Mock()
    client3 = Mock()

    chatroom_server.clients[client1] = "Alice"
    chatroom_server.clients[client2] = "Bob"
    chatroom_server.clients[client3] = "Charlie"

    return client1, client2, client3

def test_broadcast(mock_clients):
    """Test that a message is sent to all clients except the sender."""
    client1, client2, client3 = mock_clients

    chatroom_server.broadcast("Hello!", client1)

    client1.send.assert_not_called()
    client2.send.assert_called_once_with(b"Hello!")
    client3.send.assert_called_once_with(b"Hello!")

def test_broadcast_to_all_clients(mock_clients):
    """Test broadcasting when there is no sender."""
    client1, client2, client3 = mock_clients

    chatroom_server.broadcast("Server message", None)

    client1.send.assert_called_once_with(b"Server message")
    client2.send.assert_called_once_with(b"Server message")
    client3.send.assert_called_once_with(b"Server message")

def test_broadcast_removes_failed_client(mock_clients):
    """Test that a client is removed when sending fails."""
    client1, client2, client3 = mock_clients

    client2.send.side_effect = OSError("Connection lost")

    chatroom_server.broadcast("Hello!", client1)

    assert client2 not in chatroom_server.clients
    assert client3 in chatroom_server.clients
    client2.close.assert_called_once()

def test_remove_client(mock_clients):
    """Test removing a client from the connected clients."""
    client1, client2, client3 = mock_clients

    chatroom_server.remove_client(client1)

    assert client1 not in chatroom_server.clients
    assert client2 in chatroom_server.clients
    client1.close.assert_called_once()

def test_remove_client_broadcasts_disconnect(mock_clients):
    """Test that removing a client broadcasts their departure."""
    client1, client2, client3 = mock_clients

    with patch.object(chatroom_server, "broadcast") as mock_broadcast:
        chatroom_server.remove_client(client1)

    mock_broadcast.assert_called_once_with(
        "Alice has left the chat", None
    )

def test_handle_client():
    """Test handling a client joining and sending a message."""
    client = Mock()

    client.recv.side_effect = [
        b"Alice",
        b"Hello everyone!",
        b""
    ]

    with patch.object(chatroom_server, "broadcast") as mock_broadcast:
        chatroom_server.handle_client(client, ("127.0.0.1", 12345))

    assert client not in chatroom_server.clients

    assert mock_broadcast.call_args_list == [
        call("Alice has joined the chat", client),
        call("[Alice] : Hello everyone!", client),
        call("Alice has left the chat", None)
    ]

def test_handle_client_empty_username():
    """Test that a client with an empty username is rejected."""
    client = Mock()
    client.recv.return_value = b""

    with patch.object(chatroom_server, "broadcast") as mock_broadcast:
        chatroom_server.handle_client(client, ("127.0.0.1", 12345))

    mock_broadcast.assert_not_called()
    client.close.assert_called_once()

def test_handle_client_empty_message():
    """Test that empty messages are not broadcast."""
    client = Mock()

    client.recv.side_effect = [
        b"Alice",
        b"   ",
        b""
    ]

    with patch.object(chatroom_server, "broadcast") as mock_broadcast:
        chatroom_server.handle_client(client, ("127.0.0.1", 12345))

    assert mock_broadcast.call_count == 2

def test_handle_client_exception():
    """Test that client exceptions are handled."""
    client = Mock()
    client.recv.side_effect = OSError("Connection lost")

    chatroom_server.handle_client(client, ("127.0.0.1", 12345))

    client.close.assert_called_once()
    assert client not in chatroom_server.clients