import pytest
from unittest.mock import Mock, patch, call

import chatroom_client

@pytest.fixture(autouse=True)
def reset_running():
    """Reset the running state before each test."""
    chatroom_client.running = True
    yield
    chatroom_client.running = False

def test_receive_message():
    """Test receiving messages from the server."""
    client = Mock()

    client.recv.side_effect = [
        b"Hello Alice!",
        b"Welcome to the chatroom!",
        b""
    ]

    with patch("builtins.print") as mock_print:
        chatroom_client.receive_message(client)

    assert chatroom_client.running is False
    assert mock_print.call_count >= 4

def test_receive_message_disconnect():
    """Test detecting when the server disconnects."""
    client = Mock()
    client.recv.return_value = b""

    with patch("builtins.print") as mock_print:
        chatroom_client.receive_message(client)

    assert chatroom_client.running is False

    mock_print.assert_any_call("\nServer disconnected")

def test_receive_message_exception():
    """Test handling socket exceptions while receiving."""
    client = Mock()
    client.recv.side_effect = OSError("Connection lost")

    chatroom_client.receive_message(client)

    assert chatroom_client.running is False

def test_empty_username():
    """Test that an empty username is rejected."""
    with patch("builtins.input", return_value=""):
        with patch("builtins.print") as mock_print:
            chatroom_client.start_client()

    mock_print.assert_called_once_with("Username cannot be empty")

def test_start_client_successful_connection():
    """Test connecting to the server and sending a message."""
    client = Mock()

    with patch("builtins.input", side_effect=["Alice", "Hello!", "exit"]):
        with patch("socket.socket", return_value=client):
            with patch("threading.Thread") as mock_thread:
                with patch("builtins.print"):
                    chatroom_client.start_client()

    client.connect.assert_called_once_with(
        (chatroom_client.HOST, chatroom_client.PORT)
    )

    client.send.assert_called_once_with(b"Alice")
    client.sendall.assert_called_once_with(b"Hello!")
    client.close.assert_called_once()

    mock_thread.assert_called_once()

def test_start_client_empty_message():
    """Test that empty messages are not sent."""
    client = Mock()

    with patch("builtins.input", side_effect=["Alice", "   ", "exit"]):
        with patch("socket.socket", return_value=client):
            with patch("threading.Thread"):
                with patch("builtins.print"):
                    chatroom_client.start_client()

    client.sendall.assert_not_called()

def test_start_client_connection_failure():
    """Test handling a failed server connection."""
    client = Mock()
    client.connect.side_effect = ConnectionRefusedError()

    with patch("builtins.input", return_value="Alice"):
        with patch("socket.socket", return_value=client):
            with patch("builtins.print") as mock_print:
                chatroom_client.start_client()

    mock_print.assert_any_call("\nUnable to connect to the server ")
    client.close.assert_called_once()

def test_start_client_exit():
    """Test that typing exit disconnects the client."""
    client = Mock()

    with patch("builtins.input", side_effect=["Alice", "exit"]):
        with patch("socket.socket", return_value=client):
            with patch("threading.Thread"):
                with patch("builtins.print"):
                    chatroom_client.start_client()

    client.close.assert_called_once()
    client.sendall.assert_not_called()