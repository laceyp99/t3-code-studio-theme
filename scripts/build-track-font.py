"""Build the small font that draws "Worked for 4m 12s" as a play icon and 4:12.

CSS cannot read or rewrite text, so the font swaps glyphs instead. "You stopped
after" becomes a red stop square, and the ss01 feature turns the play triangle
down for an open row. The page text stays the same, and any text that is not a
duration keeps its normal letters.

    uv run --with fonttools --with brotli python scripts/build-track-font.py <jetbrains-mono.woff2>

Prints the @font-face rule to paste into studio.css. The source is the latin
700 file from the @fontsource/jetbrains-mono npm package (SIL OFL 1.1). The
output keeps the font's copyright and license fields, as the OFL requires.
"""

import base64
import io
import string
import sys

from fontTools.colorLib.builder import buildCOLR, buildCPAL
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.subset import Options, Subsetter
from fontTools.ttLib import TTFont

FEATURES = """
languagesystem DFLT dflt;
languagesystem latn dflt;
@D = [zero one two three four five six seven eight nine];
@LC = [a b c d e f g h i j k l m n o p q r s t u v w x y z];

lookup Prefix {
  sub W o r k e d space f o r space by trkstart;
  sub C o n t i n u e d space f o r space by trkstart;
  sub Y o u space s t o p p e d space a f t e r space by trkstop;
} Prefix;

lookup AddPlay { sub W by trkstart W; } AddPlay;
lookup AddPlayC { sub C by trkstart C; } AddPlayC;
lookup AddStop { sub Y by trkstop Y; } AddStop;
# No duration: "Worked", "Continued" and "You stopped this response" keep their words.
lookup Words {
  sub W' lookup AddPlay o r k e d;
  sub C' lookup AddPlayC o n t i n u e d;
  sub Y' lookup AddStop o u space s t o p p e d;
} Words;

lookup Blank {
  sub @D by [trknil trknil trknil trknil trknil trknil trknil trknil trknil trknil];
  sub period by trknil; sub space by trknil; sub s by trknil; sub m by trknil;
} Blank;
lookup Pre0 { sub trkstart by trkstart zero trkcolon; sub trkstop by trkstop zero trkcolon; } Pre0;
lookup Pre00 { sub trkstart by trkstart zero trkcolon zero; sub trkstop by trkstop zero trkcolon zero; } Pre00;
lookup Pre000 { sub trkstart by trkstart zero trkcolon zero zero; sub trkstop by trkstop zero trkcolon zero zero; } Pre000;
lookup Colon { sub h by trkcolon; sub m by trkcolon; } Colon;
lookup Colon0 { sub h by trkcolon zero; sub m by trkcolon zero; } Colon0;
lookup Hour0 { sub h by trkcolon zero zero trkcolon; } Hour0;
lookup Hour00 { sub h by trkcolon zero zero trkcolon zero; } Hour00;
lookup HourOnly { sub h by trkcolon zero zero trkcolon zero zero; } HourOnly;

# "850ms" becomes 0:00, "4.2s" and "4s" become 0:04, "42s" becomes 0:42.
lookup Short {
  sub [trkstart trkstop]' lookup Pre000 @D m s;
  sub [trkstart trkstop]' lookup Pre000 @D @D m s;
  sub [trkstart trkstop]' lookup Pre000 @D @D @D m s;
  sub [trkstart trkstop]' lookup Pre00 @D period @D s;
  sub [trkstart trkstop]' lookup Pre00 @D s;
  sub [trkstart trkstop]' lookup Pre0 @D @D s;
} Short;
lookup Millis {
  sub @D' lookup Blank @D @D m s;
  sub @D' lookup Blank @D m s;
  sub @D' lookup Blank m s;
  sub @D period' lookup Blank @D' lookup Blank s;
} Millis;
lookup MillisUnit { sub trknil m' lookup Blank s' lookup Blank; } MillisUnit;
lookup Hours {
  ignore sub @D h' @LC;
  sub @D h' lookup Colon space @D @D m;
  sub @D h' lookup Colon0 space @D m;
  sub @D h' lookup Hour0 space @D @D s;
  sub @D h' lookup Hour00 space @D s;
  sub [trkstart trkstop] @D h' lookup HourOnly;
  sub [trkstart trkstop] @D @D h' lookup HourOnly;
} Hours;
lookup Minutes {
  sub @D m' lookup Colon space @D @D s;
  sub @D m' lookup Colon0 space @D s;
} Minutes;
lookup Gaps {
  sub trkcolon space' lookup Blank @D;
  sub trkcolon zero space' lookup Blank @D;
} Gaps;
lookup Seconds {
  ignore sub [@D trknil] s' @LC;
  sub [@D trknil] s' lookup Blank;
} Seconds;

# Last, because the rules above look for trkstart.
lookup Open { sub trkstart by trkopen; } Open;

feature ccmp {
  lookup Prefix;
  lookup Words;
  lookup Short;
  lookup Millis;
  lookup MillisUnit;
  lookup Hours;
  lookup Minutes;
  lookup Gaps;
  lookup Seconds;
} ccmp;
feature ss01 {
  lookup Open;
} ss01;
"""


GREEN = (0x8F / 255, 0xBF / 255, 0x6E / 255, 1)
RED = (1, 0x6A / 255, 0x5C / 255, 1)
ICON_WIDTH = 1010


def polygon(*points: tuple[int, int]):
    pen = TTGlyphPen(None)
    pen.moveTo(points[0])
    for point in points[1:]:
        pen.lineTo(point)
    pen.closePath()
    return pen.glyph()


def main(source: str) -> None:
    font = TTFont(source)
    options = Options()
    options.layout_features = []
    options.hinting = False
    options.name_IDs = [0, 1, 2, 13, 14]
    options.name_languages = [0x409]
    subsetter = Subsetter(options)
    subsetter.populate(text=string.ascii_lowercase + string.digits + "CWY .:·")
    subsetter.subset(font)

    glyf, hmtx = font["glyf"], font["hmtx"]
    empty = TTGlyphPen(None).glyph
    colon = font.getBestCmap()[ord(":")]
    colon_width = 340
    shift = (hmtx[colon][0] - colon_width) // 2
    narrow = TTGlyphPen(font.getGlyphSet())
    font.getGlyphSet()[colon].draw(TransformPen(narrow, (1, 0, 0, 1, -shift, 0)))
    new = {
        "trkstart": (polygon((0, 0), (0, 730), (640, 365)), ICON_WIDTH),
        "trkopen": (polygon((0, 660), (720, 660), (360, 40)), ICON_WIDTH),
        "trkstop": (polygon((0, 40), (0, 690), (650, 690), (650, 40)), ICON_WIDTH),
        "trknil": (empty(), 0),
        "trkcolon": (narrow.glyph(), colon_width),
    }
    font.setGlyphOrder(font.getGlyphOrder() + list(new))
    for name, (glyph, width) in new.items():
        glyf[name] = glyph
        glyph.recalcBounds(glyf)
        hmtx[name] = (width, getattr(glyph, "xMin", 0) or 0)
    font["post"].formatType = 3.0
    if "GDEF" in font:
        del font["GDEF"]

    font["COLR"] = buildCOLR(
        {"trkstart": [("trkstart", 0)], "trkopen": [("trkopen", 0)], "trkstop": [("trkstop", 1)]},
        version=0,
    )
    font["CPAL"] = buildCPAL([[GREEN, RED]])
    addOpenTypeFeaturesFromString(font, FEATURES)
    font.flavor = "woff2"
    out = io.BytesIO()
    font.save(out)
    data = base64.b64encode(out.getvalue()).decode()
    print(f"@font-face{{font-family:sc-track;src:url(data:font/woff2;base64,{data})}}")


if __name__ == "__main__":
    main(sys.argv[1])
