"""Clean dimensioned drawings (no GD&T) of the enclosure base and lid, from the STEP geometry via hidden-line removal."""
import math, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from OCP.BRepTools import BRepTools
from OCP.BRep import BRep_Builder
from OCP.TopoDS import TopoDS_Shape, TopoDS
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_EDGE
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir, gp_Trsf, gp_Vec
from OCP.BRepAdaptor import BRepAdaptor_Curve
from OCP.GCPnts import GCPnts_QuasiUniformDeflection
from OCP.BRepBuilderAPI import BRepBuilderAPI_Transform

FONT = "DejaVu Sans"
plt.rcParams.update({"font.family": FONT, "font.size": 7})
LW = 0.7      # visible edges (mm-ish at A3)
DW = 0.3      # dimension lines

def load(path, dz=0.0):
    s = TopoDS_Shape(); BRepTools.Read_s(s, path, BRep_Builder())
    t = gp_Trsf(); t.SetTranslation(gp_Vec(0, 0, dz))
    return BRepBuilderAPI_Transform(s, t, True).Shape()

def project(shape, n, vx):
    algo = HLRBRep_Algo(); algo.Add(shape)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*n), gp_Dir(*vx))))
    algo.Update(); algo.Hide()
    h = HLRBRep_HLRToShape(algo)
    lines = []
    for comp in (h.VCompound(), h.OutLineVCompound(), h.Rg1LineVCompound()):
        if comp is None or comp.IsNull():
            continue
        e = TopExp_Explorer(comp, TopAbs_EDGE)
        while e.More():
            c = BRepAdaptor_Curve(TopoDS.Edge(e.Current()))
            d = GCPnts_QuasiUniformDeflection(c, 0.01)
            if d.IsDone() and d.NbPoints() > 1:
                pts = [(d.Value(i).X(), d.Value(i).Y()) for i in range(1, d.NbPoints() + 1)]
                lines.append(np.array(pts))
            e.Next()
    return lines

class Sheet:
    def __init__(self, title, scale, sheet):
        self.fig = plt.figure(figsize=(420 / 25.4, 297 / 25.4))
        ax = self.fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 420); ax.set_ylim(0, 297); ax.axis("off")
        self.ax = ax; self.s = scale
        ax.add_patch(Rectangle((10, 10), 400, 277, fill=False, lw=1.0))
        # title block
        x0, y0, w, h = 250, 10, 160, 36
        ax.add_patch(Rectangle((x0, y0), w, h, fill=False, lw=0.8))
        for yy in (y0 + 24, y0 + 12):
            ax.plot([x0, x0 + w], [yy, yy], lw=0.5, c="k")
        ax.plot([x0 + 100, x0 + 100], [y0, y0 + 12], lw=0.5, c="k")
        ax.text(x0 + 3, y0 + 30, title, fontsize=11, weight="bold", va="center")
        ax.text(x0 + 3, y0 + 18, "Group 4 · 24 GHz Wearable Patch Antenna · CCNY Senior Design", fontsize=7, va="center")
        ax.text(x0 + 3, y0 + 6, f"Units: mm · Scale {scale}:1 (views) · Third-angle projection", fontsize=6.5, va="center")
        ax.text(x0 + 103, y0 + 6, sheet, fontsize=7, va="center")

    def bbox(self, lines):
        a = np.vstack(lines); return a[:, 0].min(), a[:, 1].min(), a[:, 0].max(), a[:, 1].max()

    def view_at(self, lines, left, bottom, label=None, lab_off=10):
        x0, y0, x1, y1 = self.bbox(lines)
        return self.view(lines, left - x0 * self.s, bottom - y0 * self.s, label, lab_off)

    def view(self, lines, ox, oy, label=None, lab_off=10):
        """place projected lines with model point (0,0) at sheet (ox,oy)."""
        s = self.s
        for l in lines:
            self.ax.plot(ox + l[:, 0] * s, oy + l[:, 1] * s, c="k", lw=LW, solid_capstyle="round")
        if label:
            allp = np.vstack(lines); ymin = oy + allp[:, 1].min() * s
            self.ax.text(ox + (allp[:, 0].min() + allp[:, 0].max()) / 2 * s, ymin - lab_off, label, ha="center", fontsize=8, weight="bold")
        return lambda u, v: (ox + u * s, oy + v * s)

    def iso(self, lines, box=(300, 195, 400, 275)):
        x0, y0, x1, y1 = self.bbox(lines)
        s = min((box[2] - box[0]) / (x1 - x0), (box[3] - box[1]) / (y1 - y0))
        ox = (box[0] + box[2]) / 2 - (x0 + x1) / 2 * s; oy = (box[1] + box[3]) / 2 - (y0 + y1) / 2 * s
        for l in lines:
            self.ax.plot(ox + l[:, 0] * s, oy + l[:, 1] * s, c="k", lw=0.5)

    def _arrow(self, p, d):
        # filled arrowhead at p pointing along unit vector d
        L, W = 2.2, 0.7
        dx, dy = d; nx, ny = -dy, dx
        tri = [(p[0], p[1]), (p[0] - L * dx + W * nx, p[1] - L * dy + W * ny), (p[0] - L * dx - W * nx, p[1] - L * dy - W * ny)]
        self.ax.fill(*zip(*tri), c="k", lw=0)

    def dim(self, a, b, off, text=None, horiz=True):
        """linear dimension between sheet points a,b; off = offset of dim line (sheet mm, signed)."""
        ax = self.ax
        if horiz:
            y = (a[1] if off > 0 else a[1]) + off
            ya = max(a[1], b[1]) + off if off > 0 else min(a[1], b[1]) + off
            for p in (a, b):
                ax.plot([p[0], p[0]], [p[1] + (1 if off > 0 else -1), ya + (1.5 if off > 0 else -1.5)], c="k", lw=DW)
            ax.plot([a[0], b[0]], [ya, ya], c="k", lw=DW)
            sgn = 1 if b[0] > a[0] else -1
            self._arrow((a[0], ya), (-sgn, 0)); self._arrow((b[0], ya), (sgn, 0))
            ax.text((a[0] + b[0]) / 2, ya + 1.0, text, ha="center", va="bottom", fontsize=7)
        else:
            xa = max(a[0], b[0]) + off if off > 0 else min(a[0], b[0]) + off
            for p in (a, b):
                ax.plot([p[0] + (1 if off > 0 else -1), xa + (1.5 if off > 0 else -1.5)], [p[1], p[1]], c="k", lw=DW)
            ax.plot([xa, xa], [a[1], b[1]], c="k", lw=DW)
            sgn = 1 if b[1] > a[1] else -1
            self._arrow((xa, a[1]), (0, -sgn)); self._arrow((xa, b[1]), (0, sgn))
            ax.text(xa - 1.0, (a[1] + b[1]) / 2, text, ha="right" if off < 0 else "right", va="center", rotation=90, fontsize=7)

    def leader(self, p, q, text):
        ax = self.ax
        ax.plot([p[0], q[0]], [p[1], q[1]], c="k", lw=DW)
        d = np.array(p) - np.array(q); d = d / np.linalg.norm(d)
        self._arrow(p, d)
        hx = 6 if q[0] >= p[0] else -6
        ax.plot([q[0], q[0] + hx], [q[1], q[1]], c="k", lw=DW)
        ax.text(q[0] + hx + (1 if hx > 0 else -1), q[1], text, ha="left" if hx > 0 else "right", va="center", fontsize=7)

    def centermark(self, c, r):
        for dx, dy in ((1, 0), (0, 1)):
            self.ax.plot([c[0] - dx * (r + 2), c[0] + dx * (r + 2)], [c[1] - dy * (r + 2), c[1] + dy * (r + 2)], c="k", lw=0.25, dashes=(6, 1.5, 1, 1.5))

    def save(self, path):
        self.fig.savefig(path + ".pdf"); self.fig.savefig(path + ".png", dpi=200)

TOP = ((0, 0, 1), (1, 0, 0))     # screen x = +X, screen y = +Y
FRONT = ((0, -1, 0), (1, 0, 0))  # viewer at -Y; screen x = +X, screen y = +Z
RIGHT = ((1, 0, 0), (0, 1, 0))   # viewer at +X; screen x = +Y, screen y = +Z
ISO = ((0.6, -0.65, 0.48), (0.73, 0.68, 0))

# ======================================================================= BASE
base = load("out/base.brep")
Z0 = 32.965                       # base bottom -> local z = 0
S = 2.5
sh = Sheet("Enclosure Base", S, "Sheet 1 of 2 · PLA, FDM")
top = project(base, *TOP); front = project(base, *FRONT); right = project(base, *RIGHT)
F = sh.view_at([l - [0, Z0] for l in front], 60, 75, "FRONT", 34)
T = sh.view_at(top, 60, 75 + 11.5 * S + 44, "TOP", 9)
R = sh.view_at([l - [0, Z0] for l in right], 60 + 33.11 * S + 45, 75, "RIGHT", 26)
sh.iso(project(base, *ISO), box=(222, 135, 322, 245))
# top view dims
sh.dim(T(-16.555, 15.925), T(16.555, 15.925), 12, "33.11")
sh.dim(T(-13.175, 12.675), T(13.175, 12.675), -10, "26.35")
sh.dim(T(-16.555, -27.998), T(-16.555, 15.925), -12, "43.92", horiz=False)
sh.dim(T(-13.175, -12.675), T(-13.175, 12.675), 14, "25.35", horiz=False)
sh.dim(T(13.175, 3), T(15.255, 3), 0.01, "2.08")
sh.dim(T(-10.95, -10.165), T(10.95, -10.165), -27, "21.90")
sh.dim(T(10.95, -10.165), T(10.95, 10.165), 24, "20.33", horiz=False)
for sx in (-1, 1):
    for sy in (-1, 1):
        sh.centermark(T(sx * 10.95, sy * 10.165), 1.7 * S)
sh.leader(T(10.95 + 1.7 * 0.7, 10.165 + 1.7 * 0.7), T(20.5, 21), "4× Ø3.41, Ø4.44 lead-in, 4.5 deep")
# front view dims
sh.dim(F(16.555, 0), F(16.555, 11.5), 10, "11.50", horiz=False)
sh.dim(F(-16.555, 6.0), F(-16.555, 11.5), -6, "5.50", horiz=False)
sh.dim(F(-16.555, 0), F(-16.555, 6.495), -16, "6.50", horiz=False)
sh.centermark(F(0, 6.495), 4.8 * S)
sh.leader(F(-3.3 * 0.707, 6.495 - 3.3 * 0.707), F(-9, -6), "R3.30 clip")
sh.leader(F(4.8 * 0.707, 6.495 - 4.8 * 0.707), F(9, -6), "R4.80 cradle")
# right view dims
sh.dim(R(-27.998, 0), R(15.925, 0), -14, "43.92")
sh.dim(R(-27.998, 0), R(-16.055, 0), -6, "11.94")
sh.ax.text(30, 22, "Notes: 1. Heat-set inserts: M2 brass, 4 places.  2. Dimensions from the CAD model.", fontsize=6.5)
sh.save("out/drawing_base")

# ======================================================================= LID
lid = load("out/lid.brep")
Zl = 52.011
sh = Sheet("Enclosure Lid", S, "Sheet 2 of 2 · ABS, FDM")
top = project(lid, *TOP); front = project(lid, *FRONT); right = project(lid, *RIGHT)
F = sh.view_at([l - [0, Zl] for l in front], 60, 75, "FRONT", 34)
T = sh.view_at(top, 60, 75 + 11.78 * S + 44, "TOP", 9)
R = sh.view_at([l - [0, Zl] for l in right], 60 + 33.42 * S + 45, 75, "RIGHT", 22)
sh.iso(project(lid, *ISO), box=(195, 140, 290, 235))
sh.dim(T(-16.855, 15.925), T(16.565, 15.925), 10, "33.42")
sh.dim(T(-16.855, -16.495), T(-16.855, 15.925), -10, "32.42", horiz=False)
sh.dim(F(16.565, 0), F(16.565, 11.78), 10, "11.78", horiz=False)
sh.dim(F(-16.855, 11.78 - 0.88), F(-16.855, 11.78), -16, "0.88", horiz=False)
sh.dim(F(-16.855, 4.8), F(-16.855, 11.78), -6, "6.98", horiz=False)
sh.centermark(F(-0.14, 5.3), 5.765 * S)
sh.leader(F(-0.14 - 4.005 * 0.7, 5.3 + 4.005 * 0.7), F(-14, 15), "R4.00 arch")
sh.leader(F(-0.14 + 5.765 * 0.7, 5.3 + 5.765 * 0.7), F(11, 16.5), "R5.76")
sh.dim(R(-9.555, 0), R(9.555, 0), -10, "19.11")
sh.ax.text(30, 22, "Notes: 1. Wall thickness 1.28, roof thickness 0.88.  2. Four snap-fit tabs engage bumps on the base walls.  3. Dimensions from the CAD model.", fontsize=6.5)
sh.save("out/drawing_lid")
print("done")
