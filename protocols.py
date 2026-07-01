import enum
import pickle


class ProtocolType(enum.Enum):
    """
    Enum representing different protocol message types for blockchain communication.

    Values:
        DATA (0): Block data transmission.
        REQUEST (1): Request for a specific block.
        STATUS (2): Status update with network information.
        PORT_INFO (3): Information about a node's port.
        NEIGHBOR_REQUEST (4): Request additional neighbors
        CLOSE (5): Close connection message.
    """
    DATA = 0
    REQUEST = 1
    STATUS = 2
    PORT_INFO = 3
    NEIGHBOR_REQUEST = 4
    CLOSE = 5


def decode(data_bytes: bytes):
    """
    Decode a binary protocol message into its components.

    Args:
        data_bytes (bytes): The binary data to decode.

    Returns:
        tuple: A tuple containing (message_type, message_data).
    """
    dt = pickle.loads(data_bytes)
    return dt['type'], dt['data']


def encode(protocol: ProtocolType, data):
    """
    Encode a protocol message with its type and data into binary format.

    Args:
        protocol (ProtocolType): The type of protocol message.
        data: The data payload for the message.

    Returns:
        bytes: Binary representation of the protocol message.
    """
    dt = {
        'type': protocol,
        'data': data
    }
    return pickle.dumps(dt)


def decode_request(data_bytes):
    """
    Decode a block request message.

    Args:
        data_bytes (dict): The request data containing block ID and hash.

    Returns:
        tuple: A tuple containing (block_id, block_hash).
    """
    return data_bytes['id'], data_bytes['hash']