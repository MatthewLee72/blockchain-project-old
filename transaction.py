import dataclasses
import datetime
import uuid


@dataclasses.dataclass
class Transaction:
    sender: str
    receiver: str
    amount: float
    id: str = dataclasses.field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: float = dataclasses.field(default_factory=lambda: datetime.datetime.now().timestamp())
    attempts: bytes = dataclasses.field(default=0, repr=False)
    encoded: bytes = dataclasses.field(default=None, repr=False)

    def encode(self):
        self.encoded = f"{self.id},{self.sender},{self.receiver},{self.amount},{self.timestamp}".encode()
        return self.encoded

    @classmethod
    def decode(cls, data: bytes):
        tx_id, sndr, rcvr, amt, tsmp = data.decode().split(',')
        return Transaction(id=tx_id, sender=sndr, receiver=rcvr, amount=float(amt), timestamp=float(tsmp))

    def __eq__(self, other):
        if not isinstance(other, Transaction):
            return NotImplemented
        return self.id == other.id and self.amount == other.amount and \
            self.sender == other.sender and self.receiver == other.receiver

    def __hash__(self):
        return hash(self.id)
