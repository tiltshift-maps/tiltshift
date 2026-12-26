"""Lossless transport for street and roof geometry.

The worker reconstructs the same BK01 commands, including feature order,
orientation, holes, heights and masks. Deflate gets long homogeneous runs
and shorter distances. No shared dictionary or second download is required.
"""
from struct import Struct, pack, unpack_from

# The first nine bytes retain the tile address. Next come the original byte
# length and exclusive end of each column. See src/wire.ts for the inverse.
OPS, EXTRA, META, COUNTS, HEIGHT, REF, DX, DY, LONG = range(9)
STRIDES = (1,1,8,2,2,1,1,1,1)
HEADER = Struct("<4sBhhI9I")
U16 = Struct("<H")
PAIR = Struct("<hh")
MAX_BYTES = 16 << 20


def encode(data):
    if data[:4] not in (b"BK01", b"BP01") or not 9 <= len(data) <= MAX_BYTES:
        raise ValueError("Unexpected source tile")
    columns = [bytearray() for _ in range(9)]
    _walk(data, columns, True)
    # Zip sees the high bytes of a long row of counts together, and
    # repeated floor numbers separate from largely random building seeds.
    for k in (META, COUNTS, HEIGHT):
        stride = STRIDES[k]
        columns[k] = b"".join(columns[k][i::stride] for i in range(stride))
    ends = []
    offset = HEADER.size
    for col in columns:
        offset += len(col)
        ends.append(offset)
    return data[:3] + b"2" + data[4:9] + pack("<10I",len(data),*ends) + b"".join(columns)


def decode(data, *, building_commands=None, point_commands=None):
    if data[:4] not in (b"BK02", b"BP02"):
        if building_commands is not None or point_commands is not None:
            if data[:4] != b"BK01" or not 9 <= len(data) <= MAX_BYTES:
                raise ValueError("Expected a city tile")
            _walk(data, [bytearray() for _ in STRIDES], True, building_commands, point_commands)
        return data
    _, _, _, _, size, *ends = HEADER.unpack_from(data)
    if not 9 <= size <= MAX_BYTES or ends[-1] != len(data):
        raise ValueError("Invalid tile length")
    starts = [HEADER.size, *ends[:-1]]
    if any(a > b for a,b in zip(starts,ends)):
        raise ValueError("Invalid tile offsets")
    columns = [memoryview(data)[a:b] for a,b in zip(starts,ends)]
    for k in (META, COUNTS, HEIGHT):
        col = columns[k]
        rows, rem = divmod(len(col),STRIDES[k])
        if rem:
            raise ValueError("Incomplete column")
        columns[k] = bytearray(len(col))
        for i in range(STRIDES[k]):
            columns[k][i::STRIDES[k]] = col[i*rows:(i+1)*rows]
    out = bytearray(size)
    out[:9] = data[:3]+b"1"+data[4:9]
    _walk(out, columns, False, building_commands, point_commands)
    return bytes(out)


def _walk(raw, columns, writing, building_commands=None, point_commands=None):
    """One command traversal in both directions. Only coordinates need history."""
    i = 9
    cursor = [0]*len(columns)
    def move(k, length):
        nonlocal i
        if writing:
            columns[k].extend(raw[i:i+length])
        else:
            j = cursor[k]
            if j+length > len(columns[k]):
                raise ValueError("Truncated column")
            raw[i:i+length] = columns[k][j:j+length]
            cursor[k] += length
        i += length

    def count():
        move(COUNTS,2)
        return U16.unpack_from(raw,i-2)[0]

    def delta(k, v):
        if -127 <= v <= 127:
            columns[k].append(v & 255)
        else:
            columns[k].append(128)
            columns[LONG].extend(U16.pack(v & 65535))

    def read(k):
        b = columns[k][cursor[k]]
        cursor[k] += 1
        return b

    def step(k):
        v = read(k)
        if v != 128:
            return v if v < 128 else v-256
        v = U16.unpack_from(columns[LONG],cursor[LONG])[0]
        cursor[LONG] += 2
        return v

    def ring(varying=False):
        nonlocal i, unique
        x, y = anchor
        # BK02 district walls are on a half-metre grid. Anchors keep their
        # original quarter-metre precision for terrain and mask queries.
        shift = int(cmd == 3 and raw[4] == 1)
        if shift:
            x &= ~1
            y &= ~1
        for _ in range(count()):
            if writing:
                a,b = PAIR.unpack_from(raw,i)
                if shift and (a|b)&1:
                    raise ValueError("Recompile legacy districts before encoding")
                ref = 0
                if cmd == 3:
                    # Roofs on adjoining storeys frequently share a corner.
                    # The index counts distinct insertions, not vertices.
                    ref = unique-seen.get((a,b),-256)
                    if ref > 255:
                        ref = 0
                        seen[a,b] = unique
                        unique += 1
                    columns[REF].append(ref)
                if not ref:
                    delta(DX,(a-x)>>shift)
                    delta(DY,(b-y)>>shift)
                x, y = a,b
            else:
                ref = read(REF) if cmd == 3 else 0
                if ref:
                    if ref > unique:
                        raise ValueError("Invalid corner")
                    x,y = history[(unique-ref)&255]
                else:
                    x = ((x+(step(DX)<<shift)+32768)&65535)-32768
                    y = ((y+(step(DY)<<shift)+32768)&65535)-32768
                    if cmd == 3:
                        history[unique&255] = (x,y)
                        unique += 1
                PAIR.pack_into(raw,i,x,y)
            i += 4
            if varying:
                move(HEIGHT,2)

    history = [None]*256
    while i < len(raw):
        move(OPS,2)
        cmd = raw[i-2]
        anchor = (0,0)
        if cmd in (1,6):
            for _ in range(count()):
                ring()
        elif cmd in (2,9):
            move(EXTRA,3)
            profile = cmd == 9 and bool(raw[i-1]&32)
            if cmd == 9:
                move(EXTRA,4)
            ring(profile)
        elif cmd == 3:
            start = i-2
            move(META,8)
            anchor = PAIR.unpack_from(raw,i-4)
            seen = {}
            unique = 0
            for _ in range(count()):
                move(HEIGHT,2)
                varying = U16.unpack_from(raw,i-2)[0] == 0
                for _ in range(count()):
                    ring(varying)
            if building_commands is not None:
                building_commands.append(bytes(raw[start:i]))
        elif cmd == 4:
            move(EXTRA,7)
            if point_commands is not None:
                point_commands.append(bytes(raw[i-9:i]))
        elif cmd == 5:
            move(EXTRA,7)
            move(EXTRA,raw[i-1])
        elif cmd == 7:
            move(EXTRA,14)
        elif cmd == 8:
            move(EXTRA,count()*3)
        else:
            raise ValueError(f"Unexpected tile opcode {cmd}")
    if i != len(raw) or (not writing and any(n != len(col) for n,col in zip(cursor,columns))):
        raise ValueError("Inconsistent tile dimensions")
