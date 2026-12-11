
from svgwrite.shapes import Rect, Circle


def drawSquare(PDwg, left, top, sideLength, color, strokeColor):
    PDwg.add(Rect(
        insert=(left, top),
        size=(sideLength, sideLength),
        fill=color,
        stroke=strokeColor
    ))


def drawCircle(PDwg, centerX, centerY, radius, color, stroke):
    PDwg.add(Circle(
        center=(centerX, centerY),
        r=radius,
        fill=color,
        stroke=stroke
    ))


def saveSvg(PDwg, filename):
    PDwg.filename = filename
    PDwg.save(pretty=True, indent=2)
