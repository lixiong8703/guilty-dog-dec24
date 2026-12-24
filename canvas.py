"""Tiny deterministic raster canvas (stdlib only).

Draws at 2x supersample on an RGB bytearray, box-downsamples to the
final size, and writes a PNG with zlib. No assets, no network, no
randomness: the same scene code always produces the same bytes.
"""
import math
import struct
import zlib

SS = 2  # supersample factor


def _clamp(v):
    return 0 if v < 0 else 255 if v > 255 else int(v)


class Canvas:
    def __init__(self, w=1024, h=1024):
        self.w, self.h = w, h
        self.W, self.H = w * SS, h * SS
        self.px = bytearray(self.W * self.H * 3)

    # -- low level -----------------------------------------------------
    def _blend_row(self, y, x0, x1, color, alpha):
        if y < 0 or y >= self.H:
            return
        x0 = max(0, x0)
        x1 = min(self.W - 1, x1)
        if x1 < x0:
            return
        base = (y * self.W + x0) * 3
        r, g, b = color
        if alpha >= 255:
            row = bytes((r, g, b)) * (x1 - x0 + 1)
            self.px[base:base + len(row)] = row
        else:
            ia = 255 - alpha
            px = self.px
            for i in range(base, base + (x1 - x0 + 1) * 3, 3):
                px[i] = (r * alpha + px[i] * ia) // 255
                px[i + 1] = (g * alpha + px[i + 1] * ia) // 255
                px[i + 2] = (b * alpha + px[i + 2] * ia) // 255

    def _s(self, v):
        return int(round(v * SS))

    # -- fills ---------------------------------------------------------
    def vgradient(self, top, bottom, y0=0, y1=None):
        y1 = self.h if y1 is None else y1
        for yy in range(self._s(y0), self._s(y1)):
            t = (yy - self._s(y0)) / max(1, self._s(y1) - self._s(y0))
            c = tuple(_clamp(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
            self._blend_row(yy, 0, self.W - 1, c, 255)

    def rect(self, x, y, w, h, color, alpha=255):
        for yy in range(self._s(y), self._s(y + h)):
            self._blend_row(yy, self._s(x), self._s(x + w) - 1, color, alpha)

    def ellipse(self, cx, cy, rx, ry, color, alpha=255, rot=0.0):
        cx, cy, rx, ry = self._s(cx), self._s(cy), self._s(rx), self._s(ry)
        if rot == 0.0:
            for yy in range(cy - ry, cy + ry + 1):
                t = (yy - cy) / ry if ry else 0
                if abs(t) > 1:
                    continue
                dx = int(rx * math.sqrt(1 - t * t))
                self._blend_row(yy, cx - dx, cx + dx, color, alpha)
            return
        cosr, sinr = math.cos(rot), math.sin(rot)
        ext = int(math.hypot(rx, ry)) + 1
        for yy in range(cy - ext, cy + ext + 1):
            for xx in range(cx - ext, cx + ext + 1):
                dx, dy = xx - cx, yy - cy
                u = (dx * cosr + dy * sinr) / rx
                v = (-dx * sinr + dy * cosr) / ry
                if u * u + v * v <= 1.0:
                    self._blend_row(yy, xx, xx, color, alpha)

    def circle(self, cx, cy, r, color, alpha=255):
        self.ellipse(cx, cy, r, r, color, alpha)

    def ring(self, cx, cy, r, width, color, alpha=255, a0=0.0, a1=360.0):
        steps = max(24, int(r * 2))
        for i in range(steps + 1):
            ang = math.radians(a0 + (a1 - a0) * i / steps)
            self.circle(cx + r * math.cos(ang), cy + r * math.sin(ang),
                        width / 2, color, alpha)

    def polygon(self, pts, color, alpha=255):
        P = [(self._s(x), self._s(y)) for x, y in pts]
        ys = [p[1] for p in P]
        for yy in range(min(ys), max(ys) + 1):
            nodes = []
            n = len(P)
            for i in range(n):
                x1, y1 = P[i]
                x2, y2 = P[(i + 1) % n]
                if (y1 <= yy < y2) or (y2 <= yy < y1):
                    nodes.append(x1 + (yy - y1) * (x2 - x1) / (y2 - y1))
            nodes.sort()
            for i in range(0, len(nodes) - 1, 2):
                self._blend_row(yy, int(nodes[i]), int(nodes[i + 1]), color, alpha)

    def rrect(self, x, y, w, h, rad, color, alpha=255):
        self.rect(x + rad, y, w - 2 * rad, h, color, alpha)
        self.rect(x, y + rad, w, h - 2 * rad, color, alpha)
        for cx, cy in ((x + rad, y + rad), (x + w - rad, y + rad),
                       (x + rad, y + h - rad), (x + w - rad, y + h - rad)):
            self.circle(cx, cy, rad, color, alpha)

    def line(self, x1, y1, x2, y2, width, color, alpha=255):
        dist = math.hypot(x2 - x1, y2 - y1)
        steps = max(2, int(dist / max(1.0, width * 0.35)))
        for i in range(steps + 1):
            t = i / steps
            self.circle(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t,
                        width / 2, color, alpha)

    def curve(self, p0, p1, p2, width, color, alpha=255):
        """Quadratic bezier stroke."""
        prev = p0
        for i in range(1, 41):
            t = i / 40
            x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
            y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
            self.line(prev[0], prev[1], x, y, width, color, alpha)
            prev = (x, y)

    def glow(self, cx, cy, r, color, alpha=60):
        # many faint steps so the falloff has no visible banding rings
        steps = 10
        for i in range(steps, 0, -1):
            self.circle(cx, cy, r * i / steps, color, max(2, alpha // 4))

    # -- output --------------------------------------------------------
    def save_png(self, path):
        W, H, px = self.W, self.H, self.px
        raw = bytearray()
        for y in range(self.h):
            raw.append(0)
            r0 = (2 * y) * W * 3
            r1 = (2 * y + 1) * W * 3
            for x in range(self.w):
                i0 = r0 + 6 * x
                i1 = r1 + 6 * x
                raw.append((px[i0] + px[i0 + 3] + px[i1] + px[i1 + 3]) >> 2)
                raw.append((px[i0 + 1] + px[i0 + 4] + px[i1 + 1] + px[i1 + 4]) >> 2)
                raw.append((px[i0 + 2] + px[i0 + 5] + px[i1 + 2] + px[i1 + 5]) >> 2)

        def chunk(tag, data):
            c = struct.pack(">I", len(data)) + tag + data
            return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

        png = (b"\x89PNG\r\n\x1a\n"
               + chunk(b"IHDR", struct.pack(">IIBBBBB", self.w, self.h, 8, 2, 0, 0, 0))
               + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
               + chunk(b"IEND", b""))
        with open(path, "wb") as f:
            f.write(png)
        return len(png)
