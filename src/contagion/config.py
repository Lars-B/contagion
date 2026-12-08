class EdgeConfig:
    DEFAULT_EDGE_CURVE_STYLE = "bezier"

    SCALE_DEFAULT = 10
    SCALE_MIN = 1
    SCALE_MAX = 100
    SCALE_STEP = 1
    NO_SCALE_DEFAULT = 2

    THRESHOLD_DEFAULT = 0.1
    THRESHOLD_MIN = 0.0
    THRESHOLD_MAX = 0.99
    THRESHOLD_STEP = 0.01

    # this is frail and needs improvements if we increase the max value...
    THRESHOLD_MARKS = {
        i / 10: str(i / 10)
        for i in range(11)
    }

    LABEL_FONT_DEFAULT = 8
    LABEL_FONT_MIN = 1
    LABEL_FONT_MAX = 50
    LABEL_FONT_STEP = 1
    LABEL_FONT_MARK_INTERVAL = 10
    LABEL_FONT_MARKS = {
        i: str(i)
        for i in range(
            0,
            LABEL_FONT_MAX + 1,
            LABEL_FONT_MARK_INTERVAL,
        )
    }

    LABEL_OUTLINE_WIDTH = 1

    class LightMode:
        LABEL_COLOR = "#263238"
        LABEL_OUTLINE_COLOR = "#FFFFFF"

    class DarkMode:
        LABEL_COLOR = "#F1F5F9"
        LABEL_OUTLINE_COLOR = "#263238"


class NodeConfig:
    SIZE_DEFAULT = 50
    SIZE_MIN = 5
    SIZE_MAX = 200
    SIZE_STEP = 1
    SIZE_MARK_INTERVAL = 25
    SIZE_MARKS = {
        i: str(i)
        for i in range(SIZE_MIN, SIZE_MAX + 1, SIZE_MARK_INTERVAL)
    }

    LABEL_FONT_DEFAULT = 15
    LABEL_FONT_MIN = 1
    LABEL_FONT_MAX = 50
    LABEL_FONT_STEP = 1
    LABEL_FONT_MARK_INTERVAL = 10
    LABEL_FONT_MARKS = {
        i: str(i)
        for i in range(
            0,
            LABEL_FONT_MAX + 1,
            LABEL_FONT_MARK_INTERVAL,
        )
    }

    LABEL_OUTLINE_WIDTH = 1

    class LightMode:
        LABEL_COLOR = "#242424"
        LABEL_OUTLINE_COLOR = "#FFFFFF"
        DEFAULT_NODE_COLOR = "#4A9DAE"

    class DarkMode:
        LABEL_COLOR = "#F0F0F0"
        LABEL_OUTLINE_COLOR = "#252525"
        DEFAULT_NODE_COLOR = "#4A9DAE"

    DEFAULT_SHAPE_SELECTION = 'adaptive'

    # This is used for node shape dropdown and node style functions
    NODE_SHAPE_MODES = {
        # Special strategy
        "Adaptive": "adaptive",
        # Regular Shapes
        "Circles": "ellipse",
        "Rectangles": "rectangle",
        "Triangles": "triangle",
        "Round-rectangle": "round-rectangle",
        "Round-triangle": "round-triangle",
        "Barrel": "barrel",
        "Diamond": "diamond",
        "Round-diamond": "round-diamond",
        "Pentagon": "pentagon",
        "Round-pentagon": "round-pentagon",
        "Hexagon": "hexagon",
        "Concave-hexagon": "concave-hexagon",
        "Round-hexagon": "round-hexagon",
        "Heptagon": "heptagon",
        "Octagon": "octagon",
        "Star": "star",
        "Tag": "tag",
        "Round-tag": "round-tag",
        "Vee": "vee",
    }

    AVAILABLE_HEATMAP_COLORMAPS = [
        "viridis",
        "plasma",
        "inferno",
        "magma",
        "cividis",
        "coolwarm",
    ]

    class HoverInformation:
        EXCLUDED_FROM_DISPLAY = {
            "color",
            "shape",
            "timeStamp",
            "legend"
        }


class GraphConfig:
    DEFAULT_LAYOUT = "dagre"


class StatsPanelConfig:
    MIN_CATEGORIES = 2
    MAX_CATEGORIES = 10
    # Font size in pixel (px) inserted into html style
    HEADER_FONT_SIZE = 35
    TEXT_FONT_SIZE = 30
