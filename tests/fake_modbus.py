"""In-memory stand-in for the HERU unit's Modbus server."""

from types import SimpleNamespace


class FakeModbusClient:
    """Replaces pymodbus' AsyncModbusTcpClient.

    Registers are keyed by the addresses used in the register map and in const.py,
    e.g. "3x00002". Registers that are not set read as 0.
    """

    def __init__(self) -> None:
        """Initialize a unit that is reachable and accepts writes."""
        self.registers: dict[str, int | bool] = {}
        self.writes: list[tuple[str, int | bool]] = []
        self.reachable = True
        self.reject_writes = False
        self.connected = False

    def set_signed(self, address: str, value: int) -> None:
        """Store a signed value the way it is sent on the wire (two's complement)."""
        self.registers[address] = value & 0xFFFF

    async def connect(self) -> bool:
        """Connect; like pymodbus, report failure instead of raising."""
        self.connected = self.reachable
        return self.connected

    def close(self) -> None:
        """Close the connection."""
        self.connected = False

    def _read(self, prefix: str, address: int, count: int) -> list:
        if not self.connected:
            raise ConnectionError("not connected")
        return [
            self.registers.get(f"{prefix}x{address + i + 1:05}", 0)
            for i in range(count)
        ]

    def _read_bits(self, prefix: str, address: int, count: int) -> SimpleNamespace:
        # Bits are sent in whole bytes, so pymodbus returns a multiple of 8.
        padded = -(-count // 8) * 8
        bits = [bool(bit) for bit in self._read(prefix, address, count)]
        return SimpleNamespace(bits=bits + [False] * (padded - count))

    async def read_coils(self, address, *, count, device_id):
        """Read 0x registers."""
        return self._read_bits("0", address, count)

    async def read_discrete_inputs(self, address, *, count, device_id):
        """Read 1x registers."""
        return self._read_bits("1", address, count)

    async def read_input_registers(self, address, *, count, device_id):
        """Read 3x registers."""
        return SimpleNamespace(registers=self._read("3", address, count))

    async def read_holding_registers(self, address, *, count, device_id):
        """Read 4x registers."""
        return SimpleNamespace(registers=self._read("4", address, count))

    def _write(self, prefix: str, address: int, value: int | bool) -> SimpleNamespace:
        if not self.reject_writes:
            key = f"{prefix}x{address + 1:05}"
            self.registers[key] = value
            self.writes.append((key, value))
        return SimpleNamespace(isError=lambda: self.reject_writes)

    async def write_coil(self, address, value, *, device_id):
        """Write a 0x register."""
        return self._write("0", address, value)

    async def write_register(self, address, value, *, device_id):
        """Write a 4x register."""
        return self._write("4", address, value)
