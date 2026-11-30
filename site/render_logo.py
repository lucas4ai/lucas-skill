#!/usr/bin/env python3
"""Render site/assets/logo-512.png and logo-32.png from the hub-spoke emblem."""
import math
import struct
import zlib
from pathlib import Path

ASSETS = Path(__file__).resolve().parent / "assets"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def badge_gradient(t):
    t = max(0.0, min(1.0, t))
    if t < 0.5:
        return lerp((207, 106, 65), (177, 78, 47), t / 0.5)
    return lerp((177, 78, 47), (143, 61, 35), (t - 0.5) / 0.5)


def blend(row, index, color, alpha):
    if alpha <= 0:
        return
    for i in range(3):
        row[index + i] = int(row[index + i] * (1 - alpha) + color[i] * alpha)


def inside_rounded(x, y, x0, y0, x1, y1, r):
    if x < x0 or x > x1 or y < y0 or y > y1:
        return False
    cx = min(max(x, x0 + r), x1 - r)
    cy = min(max(y, y0 + r), y1 - r)
    return (x - cx) ** 2 + (y - cy) ** 2 <= r * r


def seg_dist(px, py, ax, ay, bx, by):
    vx, vy = bx - ax, by - ay
    wx, wy = px - ax, py - ay
    l2 = vx * vx + vy * vy
    t = max(0.0, min(1.0, (wx * vx + wy * vy) / l2)) if l2 else 0.0
    return math.hypot(px - (ax + t * vx), py - (ay + t * vy))


def png_chunk(kind, data):
    return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)


SPOKES = [(256, 256, 136, 136), (256, 256, 376, 136), (256, 256, 136, 376), (256, 256, 376, 376)]
NODES = [(104, 104), (344, 104), (104, 344), (344, 344)]
PLUSES = [(96, 96), (416, 96), (96, 416), (416, 416)]


def render_logo(size=512):
    s = size / 512.0
    rows = []
    for y in range(size):
        row = bytearray([0])
        for x in range(size):
            index = 1 + 4 * x
            px, py = x + 0.5, y + 0.5
            if not inside_rounded(px, py, 36 * s, 36 * s, 476 * s, 476 * s, 112 * s):
                row.extend((0, 0, 0, 0))
                continue
            t = ((px - 36 * s) + (py - 36 * s)) / (880 * s)
            row.extend(badge_gradient(t))
            row.append(255)
            dist_c = math.hypot(px - 256 * s, py - 256 * s)
            for gr, ga in ((202, 0.05), (222, 0.04), (242, 0.03)):
                if abs(dist_c - gr * s) <= 0.9 * s:
                    blend(row, index, (255, 253, 249), ga)
            glow_v = max(0.0, 1.0 - math.dist((px, py), (170 * s, 150 * s)) / (560 * s))
            blend(row, index, (251, 243, 228), 0.30 * glow_v)
            if inside_rounded(px, py, 52 * s, 52 * s, 460 * s, 460 * s, 100 * s) and not inside_rounded(px, py, 62 * s, 62 * s, 450 * s, 450 * s, 90 * s):
                blend(row, index, (255, 253, 249), 0.28)
            if 185 * s <= dist_c <= 191 * s:
                ang = math.atan2(py - 256 * s, px - 256 * s)
                if ((ang + math.pi) % (2 * math.pi / 48)) <= 1.7 / 188:
                    blend(row, index, (255, 253, 249), 0.42)
            if abs(dist_c - 199 * s) <= 0.8 * s:
                blend(row, index, (255, 253, 249), 0.16)
            for ax, ay, bx, by in SPOKES:
                d = seg_dist(px, py, ax * s, ay * s, bx * s, by * s)
                if d <= 10 * s:
                    blend(row, index, (255, 253, 249), 0.22)
                if d <= 3.5 * s:
                    blend(row, index, (255, 253, 249), 0.95)
            for nx, ny in NODES:
                if inside_rounded(px, py, (nx - 6) * s, (ny - 6) * s, (nx + 70) * s, (ny + 70) * s, 22 * s) and not inside_rounded(px, py, (nx + 6) * s, (ny + 6) * s, (nx + 58) * s, (ny + 58) * s, 10 * s):
                    blend(row, index, (255, 253, 249), 0.24)
                if inside_rounded(px, py, nx * s, ny * s, (nx + 64) * s, (ny + 64) * s, 16 * s) and not inside_rounded(px, py, (nx + 7) * s, (ny + 7) * s, (nx + 57) * s, (ny + 57) * s, 12 * s):
                    blend(row, index, (255, 253, 249), 0.95)
                if inside_rounded(px, py, (nx + 24) * s, (ny + 24) * s, (nx + 40) * s, (ny + 40) * s, 5 * s):
                    blend(row, index, (255, 253, 249), 0.92)
            if inside_rounded(px, py, 212 * s, 218 * s, 314 * s, 320 * s, 26 * s):
                blend(row, index, (93, 42, 23), 0.35)
            if inside_rounded(px, py, 206 * s, 206 * s, 306 * s, 306 * s, 26 * s):
                bt = ((px - 206 * s) + (py - 206 * s)) / (200 * s)
                blend(row, index, lerp((255, 253, 249), (243, 233, 223), max(0.0, min(1.0, bt))), 1.0)
            if inside_rounded(px, py, 217 * s, 217 * s, 295 * s, 295 * s, 18 * s) and not inside_rounded(px, py, 223 * s, 223 * s, 289 * s, 289 * s, 15 * s):
                blend(row, index, (177, 78, 47), 0.4)
            if inside_rounded(px, py, 243 * s, 243 * s, 269 * s, 269 * s, 8 * s):
                blend(row, index, (177, 78, 47), 1.0)
            if inside_rounded(px, py, 249 * s, 249 * s, 257 * s, 257 * s, 3 * s):
                blend(row, index, (251, 243, 228), 0.85)
            for mx, my in PLUSES:
                if seg_dist(px, py, mx * s, my * s, mx * s, (my + 14) * s) <= 1.5 * s or seg_dist(px, py, (mx - 7) * s, (my + 7) * s, (mx + 7) * s, (my + 7) * s) <= 1.5 * s:
                    blend(row, index, (255, 253, 249), 0.5)
        rows.append(row)
    raw = b"".join(bytes(r) for r in rows)
    png = b"\x89PNG\r\n\x1a\n"
    png += png_chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
    png += png_chunk(b"IDAT", zlib.compress(raw, 9))
    png += png_chunk(b"IEND", b"")
    return png


def downscale(png_bytes, factor):
    # parse IHDR then average blocks (RGBA 8-bit, no interlace)
    pos = 8
    idat = b""
    width = height = 0
    while pos < len(png_bytes):
        length = struct.unpack(">I", png_bytes[pos:pos + 4])[0]
        kind = png_bytes[pos + 4:pos + 8]
        data = png_bytes[pos + 8:pos + 8 + length]
        if kind == b"IHDR":
            width, height = struct.unpack(">II", data[:8])
        elif kind == b"IDAT":
            idat += data
        pos += 12 + length
    raw = zlib.decompress(idat)
    stride = width * 4 + 1
    pixels = []
    for y in range(height):
        row_start = y * stride
        filter_type = raw[row_start]
        row = raw[row_start + 1:row_start + stride]
        prev = pixels[y - 1] if y > 0 else bytearray(width * 4)
        out = bytearray(width * 4)
        if filter_type == 0:
            out = bytearray(row)
        elif filter_type == 1:
            for i in range(len(row)):
                out[i] = (row[i] + (out[i - 4] if i >= 4 else 0)) & 0xFF
        elif filter_type == 2:
            for i in range(len(row)):
                out[i] = (row[i] + prev[i]) & 0xFF
        elif filter_type == 3:
            for i in range(len(row)):
                left = out[i - 4] if i >= 4 else 0
                out[i] = (row[i] + ((left + prev[i]) >> 1)) & 0xFF
        elif filter_type == 4:
            for i in range(len(row)):
                a = out[i - 4] if i >= 4 else 0
                b = prev[i]
                c = prev[i - 4] if i >= 4 else 0
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                pr = a if (pa <= pb and pa <= pc) else (b if pb <= pc else c)
                out[i] = (row[i] + pr) & 0xFF
        pixels.append(out)
    small = width // factor
    rows_out = []
    for sy in range(small):
        row = bytearray([0])
        for sx in range(small):
            sums = [0, 0, 0, 0]
            for dy in range(factor):
                src_row = pixels[sy * factor + dy]
                for dx in range(factor):
                    idx = (sx * factor + dx) * 4
                    for ch in range(4):
                        sums[ch] += src_row[idx + ch]
            n = factor * factor
            row.extend(v // n for v in sums)
        rows_out.append(row)
    raw2 = b"".join(bytes(r) for r in rows_out)
    png = b"\x89PNG\r\n\x1a\n"
    png += png_chunk(b"IHDR", struct.pack(">IIBBBBB", small, small, 8, 6, 0, 0, 0))
    png += png_chunk(b"IDAT", zlib.compress(raw2, 9))
    png += png_chunk(b"IEND", b"")
    return png


if __name__ == "__main__":
    big = render_logo(512)
    (ASSETS / "logo-512.png").write_bytes(big)
    (ASSETS / "logo-32.png").write_bytes(downscale(big, 16))
    print("logo-512.png + logo-32.png written")
