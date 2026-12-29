#!/usr/bin/env python3
"""Generate cozy Pinecone Valley PNG icons using Python stdlib only."""
import math
import os
import struct
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS_DIR = os.path.join(ROOT, "icons")


def make_chunk(chunk_type: bytes, data: bytes) -> bytes:
    chunk = chunk_type + data
    crc = zlib.crc32(chunk) & 0xFFFFFFFF
    return struct.pack(">I", len(data)) + chunk + struct.pack(">I", crc)


def write_png(path: str, width: int, height: int, rgba_bytes: bytes) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = bytearray()
    stride = width * 4
    for y in range(height):
        raw.append(0)
        raw.extend(rgba_bytes[y * stride : (y + 1) * stride])
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 6, 0, 0, 0)
    idat = zlib.compress(bytes(raw), level=6)
    png = b"\x89PNG\r\n\x1a\n" + make_chunk(b"IHDR", ihdr) + make_chunk(b"IDAT", idat) + make_chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)


def clamp(v: float, lo: float = 0.0, hi: float = 1.0) -> float:
    return lo if v < lo else (hi if v > hi else v)


def lerp(a: float, b: float, t: float) -> float:
    return a + (b - a) * t


def blend(dst, r: float, g: float, b: float, a: float):
    a = clamp(a)
    if a <= 0.0:
        return dst
    dr, dg, db, da = dst
    out_a = a + da * (1.0 - a)
    if out_a <= 0.0:
        return (0.0, 0.0, 0.0, 0.0)
    return (
        (r * a + dr * da * (1.0 - a)) / out_a,
        (g * a + dg * da * (1.0 - a)) / out_a,
        (b * a + db * da * (1.0 - a)) / out_a,
        out_a,
    )


def sd_triangle(px, py, ax, ay, bx, by, cx, cy):
    def edge(x1, y1, x2, y2):
        ex, ey = x2 - x1, y2 - y1
        wx, wy = px - x1, py - y1
        t = clamp((wx * ex + wy * ey) / max(1e-6, ex * ex + ey * ey))
        d = math.hypot(wx - ex * t, wy - ey * t)
        s = ex * wy - ey * wx
        return d, s

    d1, s1 = edge(ax, ay, bx, by)
    d2, s2 = edge(bx, by, cx, cy)
    d3, s3 = edge(cx, cy, ax, ay)
    d = min(d1, d2, d3)
    inside = (s1 >= 0 and s2 >= 0 and s3 >= 0) or (s1 <= 0 and s2 <= 0 and s3 <= 0)
    return -d if inside else d


def render_icon(size: int) -> bytes:
    buf = bytearray(size * size * 4)
    aa = max(1.2, size * 0.008)

    stars = [
        (0.22, 0.22, 0.022),
        (0.79, 0.19, 0.020),
        (0.16, 0.42, 0.015),
        (0.84, 0.38, 0.016),
    ]

    for y in range(size):
        ny = (y + 0.5) / size
        for x in range(size):
            nx = (x + 0.5) / size

            # Warm dusk forest sky -> golden horizon
            t = clamp(ny * 1.15)
            br = lerp(22.0, 47.0, t)
            bg = lerp(78.0, 133.0, t)
            bb = lerp(99.0, 90.0, t)

            # Warm amber sunset glow behind mountains
            rd = math.hypot(nx - 0.5, ny - 0.56)
            glow = math.exp(-rd * rd * 6.5) * 0.55
            br = lerp(br, 251.0, glow)
            bg = lerp(bg, 191.0, glow)
            bb = lerp(bb, 36.0, glow)
            col = (br, bg, bb, 1.0)

            # Twinkling stars
            for sx, sy, sr in stars:
                d = math.hypot(nx - sx, ny - sy) - sr
                if d < 0.015:
                    col = blend(col, 254.0, 249.0, 195.0, clamp(0.5 - d * size / aa))

            # Sun / moon disc peeking behind pine
            d_sun = math.hypot(nx - 0.5, ny - 0.34) - 0.16
            if d_sun < 0.02:
                col = blend(col, 254.0, 240.0, 138.0, clamp(0.5 - d_sun * size / aa) * 0.92)

            # Cozy rolling meadow hill
            hill_y = 0.72 + math.sin((nx - 0.1) * math.pi * 1.2) * 0.06
            if ny > hill_y - 0.02:
                a_h = clamp((ny - hill_y) * size / aa + 0.5)
                ht = clamp((ny - hill_y) / 0.28)
                col = blend(col, lerp(74.0, 22.0, ht), lerp(222.0, 101.0, ht), lerp(128.0, 52.0, ht), a_h)

            # Pine trunk
            if 0.455 <= nx <= 0.545 and 0.62 <= ny <= 0.80:
                col = blend(col, 120.0, 53.0, 15.0, 1.0)

            # Three layered stylized pine tiers
            tiers = [
                (0.50, 0.43, 0.24, 0.66, 0.76, 0.66, (21.0, 128.0, 61.0)),
                (0.50, 0.30, 0.29, 0.53, 0.71, 0.53, (22.0, 163.0, 74.0)),
                (0.50, 0.18, 0.34, 0.40, 0.66, 0.40, (74.0, 222.0, 128.0)),
            ]
            for ax, ay, bx, by, cx, cy, rgb in tiers:
                d_t = sd_triangle(nx, ny, ax, ay, bx, by, cx, cy)
                if d_t < 0.02:
                    a_t = clamp(0.5 - d_t * size / aa)
                    col = blend(col, rgb[0], rgb[1], rgb[2], a_t)

            # Little campfire glow at bottom-right
            d_fg = math.hypot(nx - 0.74, ny - 0.79)
            col = blend(col, 251.0, 146.0, 60.0, math.exp(-d_fg * d_fg * 60.0) * 0.65)
            d_fl = math.hypot(nx - 0.74, ny - 0.79) - 0.048
            if d_fl < 0.02:
                col = blend(col, 254.0, 240.0, 138.0, clamp(0.5 - d_fl * size / aa))

            # Cozy cabin tent bottom-left
            d_tent = sd_triangle(nx, ny, 0.28, 0.62, 0.14, 0.80, 0.42, 0.80)
            if d_tent < 0.02:
                col = blend(col, 249.0, 115.0, 22.0, clamp(0.5 - d_tent * size / aa))
            d_door = sd_triangle(nx, ny, 0.28, 0.69, 0.23, 0.80, 0.33, 0.80)
            if d_door < 0.02:
                col = blend(col, 67.0, 20.0, 7.0, clamp(0.5 - d_door * size / aa))

            # Cute golden pinecone charm at top of tree
            d_pc = math.hypot(nx - 0.50, ny - 0.17) - 0.042
            if d_pc < 0.02:
                col = blend(col, 250.0, 204.0, 21.0, clamp(0.5 - d_pc * size / aa))

            idx = (y * size + x) * 4
            buf[idx] = int(clamp(col[0], 0, 255))
            buf[idx + 1] = int(clamp(col[1], 0, 255))
            buf[idx + 2] = int(clamp(col[2], 0, 255))
            buf[idx + 3] = int(clamp(col[3] * 255.0, 0, 255))
    return bytes(buf)


def main() -> None:
    for filename, size in [("icon-192.png", 192), ("icon-512.png", 512), ("apple-touch-icon.png", 180)]:
        path = os.path.join(ICONS_DIR, filename)
        write_png(path, size, size, render_icon(size))
        print(f"Generated {path} ({size}x{size}, {os.path.getsize(path)} bytes)")


if __name__ == "__main__":
    main()
