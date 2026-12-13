import struct
import unittest
import zlib

from paperfig.image_validation import png_dimensions


SIGNATURE = b"\x89PNG\r\n\x1a\n"
CHANNELS = {0:1, 2:3, 3:1, 4:2, 6:4}
DEPTHS = {0:(1,2,4,8,16), 2:(8,16), 3:(1,2,4,8), 4:(8,16), 6:(8,16)}


def chunk(kind, payload):
    return (struct.pack(">I", len(payload)) + kind + payload
            + struct.pack(">I", zlib.crc32(kind + payload) & 0xffffffff))


def png(width=1, height=1, depth=8, color=6, *, chunks=None, filter_byte=0):
    row_bytes = (width * CHANNELS[color] * depth + 7) // 8
    pixels = b"".join(bytes([filter_byte]) + bytes(row_bytes) for _ in range(height))
    header = struct.pack(">IIBBBBB", width, height, depth, color, 0, 0, 0)
    payload = [chunk(b"IHDR", header)]
    if color == 3:
        payload.append(chunk(b"PLTE", b"\x00\x00\x00"))
    if chunks is None:
        payload.append(chunk(b"IDAT", zlib.compress(pixels)))
    else:
        payload.extend(chunks)
    payload.append(chunk(b"IEND", b""))
    return SIGNATURE + b"".join(payload)


class PngValidationTests(unittest.TestCase):
    def test_all_supported_color_types_and_bit_depths(self):
        for color, depths in DEPTHS.items():
            for depth in depths:
                with self.subTest(color=color, depth=depth):
                    self.assertEqual(png_dimensions(png(depth=depth, color=color)), (1, 1))

    def test_consecutive_idat_chunks_and_ancillary_chunks(self):
        header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
        compressed = zlib.compress(b"\x00\x00\x00\x00\x00")
        split = len(compressed) // 2
        valid = SIGNATURE + header + chunk(b"tEXt", b"source\x00test")
        valid += chunk(b"IDAT", compressed[:split]) + chunk(b"IDAT", compressed[split:])
        valid += chunk(b"IEND", b"")
        self.assertEqual(png_dimensions(valid), (1, 1))

        interrupted = SIGNATURE + header + chunk(b"IDAT", compressed[:split])
        interrupted += chunk(b"tEXt", b"source\x00test")
        interrupted += chunk(b"IDAT", compressed[split:]) + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(interrupted))

    def test_rejects_bad_crc_truncation_trailing_and_bad_zlib(self):
        valid = png()
        damaged = bytearray(valid)
        damaged[29] ^= 1
        self.assertIsNone(png_dimensions(bytes(damaged)))
        self.assertIsNone(png_dimensions(valid[:-12]))
        self.assertIsNone(png_dimensions(valid + b"trailing"))

        header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 6, 0, 0, 0))
        malformed = SIGNATURE + header + chunk(b"IDAT", b"not-zlib") + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(malformed))
        self.assertIsNone(png_dimensions(png(filter_byte=5)))

    def test_rejects_invalid_chunk_order_and_palette(self):
        valid = png()
        header, data = valid[8:33], valid[33:-12]
        duplicate_header = SIGNATURE + header + header + data + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(duplicate_header))

        indexed_header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 1, 3, 0, 0, 0))
        indexed_data = chunk(b"IDAT", zlib.compress(b"\x00\x00"))
        missing_palette = SIGNATURE + indexed_header + indexed_data + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(missing_palette))

        gray_header = chunk(b"IHDR", struct.pack(">IIBBBBB", 1, 1, 8, 0, 0, 0, 0))
        gray_palette = SIGNATURE + gray_header + chunk(b"PLTE", b"\x00\x00\x00")
        gray_palette += chunk(b"IDAT", zlib.compress(b"\x00\x00")) + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(gray_palette))

        bad_palette = SIGNATURE + indexed_header + chunk(b"PLTE", b"\x00\x00\x00\x01\x01\x01\x02\x02\x02")
        bad_palette += indexed_data + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(bad_palette))

        unknown_critical = SIGNATURE + header + chunk(b"ABCD", b"") + data + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(unknown_critical))
        invalid_reserved = SIGNATURE + header + chunk(b"tExT", b"x") + data + chunk(b"IEND", b"")
        self.assertIsNone(png_dimensions(invalid_reserved))

    def test_resource_limits_and_argument_validation(self):
        self.assertIsNone(png_dimensions(png(width=3), max_pixels=2))
        self.assertIsNone(png_dimensions(png(width=3), max_dimension=2))
        self.assertIsNone(png_dimensions(png(width=3), max_decoded_bytes=1))
        self.assertIsNone(png_dimensions(png(), max_bytes=32))
        self.assertIsNone(png_dimensions(bytearray(png())))
        for kwargs in ({"max_bytes":True}, {"max_pixels":0},
                       {"max_decoded_bytes":-1}, {"max_dimension":False}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                png_dimensions(png(), **kwargs)


if __name__ == "__main__":
    unittest.main()
