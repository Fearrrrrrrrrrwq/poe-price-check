"""Zrzut fragmentu okna gry i rozpoznawanie tekstu silnikiem OCR z Windows.

OCR jest wbudowany w system, wiec nie dokladamy modeli ani ciezkich bibliotek.
Obraz nie opuszcza komputera i nigdzie nie jest zapisywany.
"""

import ctypes
from ctypes import wintypes

from winrt.windows.globalization import Language
from winrt.windows.graphics.imaging import BitmapPixelFormat, SoftwareBitmap
from winrt.windows.media.ocr import OcrEngine
from winrt.windows.storage.streams import DataWriter

# Wlasne uchwyty DLL: ustawianie argtypes na wspolnym ctypes.windll zmienialoby
# zachowanie tych samych funkcji w innych modulach.
user32 = ctypes.WinDLL("user32")
gdi32 = ctypes.WinDLL("gdi32")

_PER_MONITOR_V2 = ctypes.c_void_p(-4)
_SRCCOPY = 0x00CC0020
_HALFTONE = 4


class _BitmapInfo(ctypes.Structure):
    _fields_ = [
        ("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG),
        ("biHeight", wintypes.LONG), ("biPlanes", wintypes.WORD),
        ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD),
        ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG),
        ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD),
        ("biClrImportant", wintypes.DWORD), ("bmiColors", wintypes.DWORD * 3),
    ]


_H = ctypes.c_void_p
_I = ctypes.c_int
for _lib, _name, _res, _args in (
    (user32, "SetThreadDpiAwarenessContext", _H, [_H]),
    (user32, "GetDC", _H, [_H]),
    (user32, "ReleaseDC", _I, [_H, _H]),
    (user32, "GetClientRect", wintypes.BOOL, [_H, ctypes.POINTER(wintypes.RECT)]),
    (user32, "ClientToScreen", wintypes.BOOL, [_H, ctypes.POINTER(wintypes.POINT)]),
    (gdi32, "CreateCompatibleDC", _H, [_H]),
    (gdi32, "CreateCompatibleBitmap", _H, [_H, _I, _I]),
    (gdi32, "SelectObject", _H, [_H, _H]),
    (gdi32, "SetStretchBltMode", _I, [_H, _I]),
    (gdi32, "StretchBlt", wintypes.BOOL,
     [_H, _I, _I, _I, _I, _H, _I, _I, _I, _I, wintypes.DWORD]),
    (gdi32, "GetDIBits", _I,
     [_H, _H, wintypes.UINT, wintypes.UINT, _H, _H, wintypes.UINT]),
    (gdi32, "DeleteObject", wintypes.BOOL, [_H]),
    (gdi32, "DeleteDC", wintypes.BOOL, [_H]),
):
    _func = getattr(_lib, _name)
    _func.restype, _func.argtypes = _res, _args


class physical_pixels:
    """Na czas bloku watek liczy w prawdziwych pikselach, nie przeskalowanych.

    Przy skalowaniu Windows innym niz 100% system podaje programowi pomniejszone
    wspolrzedne i zrzut trafialby w zle miejsce.
    """

    def __enter__(self):
        self._previous = user32.SetThreadDpiAwarenessContext(_PER_MONITOR_V2)

    def __exit__(self, *_exc):
        if self._previous:
            user32.SetThreadDpiAwarenessContext(self._previous)


def client_area(hwnd: int) -> tuple[int, int, int, int]:
    """Wnetrze okna na ekranie: lewo, gora, szerokosc, wysokosc."""
    rect, origin = wintypes.RECT(), wintypes.POINT()
    with physical_pixels():
        user32.GetClientRect(hwnd, ctypes.byref(rect))
        user32.ClientToScreen(hwnd, ctypes.byref(origin))
    return origin.x, origin.y, rect.right, rect.bottom


class Snapshot:
    """Jeden zrzut wycinka ekranu, trzymany w pamieci do wielokrotnego odczytu."""

    def __init__(self, x: int, y: int, width: int, height: int) -> None:
        with physical_pixels():
            screen = user32.GetDC(None)
            self._dc = gdi32.CreateCompatibleDC(screen)
            self._bitmap = gdi32.CreateCompatibleBitmap(screen, width, height)
            self._previous = gdi32.SelectObject(self._dc, self._bitmap)
            copied = gdi32.StretchBlt(self._dc, 0, 0, width, height,
                                      screen, x, y, width, height, _SRCCOPY)
            user32.ReleaseDC(None, screen)
        if not copied:
            self.close()
            raise OSError("StretchBlt")

    def close(self) -> None:
        gdi32.SelectObject(self._dc, self._previous)
        gdi32.DeleteObject(self._bitmap)
        gdi32.DeleteDC(self._dc)

    def __enter__(self):
        return self

    def __exit__(self, *_exc) -> None:
        self.close()

    def pixels(self, x: int, y: int, width: int, height: int,
               out_width: int, out_height: int) -> bytes:
        """Fragment zrzutu przeskalowany do zadanego rozmiaru, jako surowe BGRA."""
        memory = gdi32.CreateCompatibleDC(self._dc)
        bitmap = gdi32.CreateCompatibleBitmap(self._dc, out_width, out_height)
        previous = gdi32.SelectObject(memory, bitmap)
        try:
            gdi32.SetStretchBltMode(memory, _HALFTONE)
            gdi32.StretchBlt(memory, 0, 0, out_width, out_height,
                             self._dc, x, y, width, height, _SRCCOPY)
            # GetDIBits wymaga bitmapy odlaczonej od kontekstu.
            gdi32.SelectObject(memory, previous)
            info = _BitmapInfo(biSize=40, biWidth=out_width, biHeight=-out_height,
                               biPlanes=1, biBitCount=32)
            buffer = ctypes.create_string_buffer(out_width * out_height * 4)
            if not gdi32.GetDIBits(memory, bitmap, 0, out_height, buffer,
                                   ctypes.byref(info), 0):
                raise OSError("GetDIBits")
            return buffer.raw
        finally:
            gdi32.SelectObject(memory, previous)
            gdi32.DeleteObject(bitmap)
            gdi32.DeleteDC(memory)


_engine = None


def _ocr_engine():
    """Angielski, jesli jest zainstalowany, inaczej jezyk uzytkownika."""
    global _engine
    if _engine is None:
        _engine = (OcrEngine.try_create_from_language(Language("en-US"))
                   or OcrEngine.try_create_from_user_profile_languages())
    return _engine


def ocr_available() -> bool:
    return _ocr_engine() is not None


def recognize(pixels: bytes, width: int, height: int) -> list[tuple]:
    """Linie tekstu jako (tekst, lewo, gora, prawo, dol)."""
    writer = DataWriter()
    writer.write_bytes(pixels)
    bitmap = SoftwareBitmap.create_copy_from_buffer(
        writer.detach_buffer(), BitmapPixelFormat.BGRA8, width, height)
    lines = []
    for line in _ocr_engine().recognize_async(bitmap).get().lines:
        boxes = [word.bounding_rect for word in line.words]
        lines.append((line.text,
                      min(b.x for b in boxes), min(b.y for b in boxes),
                      max(b.x + b.width for b in boxes),
                      max(b.y + b.height for b in boxes)))
    return lines
