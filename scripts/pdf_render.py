# Xuất PDF từ DXF theo chuẩn xtended (skill ho-so-cad-trien-khai, file skill/layer_net_in.md mục 4).
# Có sẵn bản vá ezdxf: trong viewport không nhân mẫu nét thêm 1/tỷ lệ viewport (lỗi ezdxf 1.4.x làm nét đứt in thành nét liền).
# Dùng: python3 -I pdf_render.py in.dxf out.pdf [layout1 layout2 ...]   (bỏ trống = mọi layout giấy, theo thứ tự tab)
# Cần: ezdxf, matplotlib. Màu in xem như ảnh xem trước; bản in chính thức vẫn Publish từ AutoCAD với xtended.ctb.
import sys
import ezdxf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from ezdxf.addons.drawing import RenderContext, Frontend, pipeline
from ezdxf.addons.drawing.matplotlib import MatplotlibBackend
from ezdxf.addons.drawing.config import Configuration, LinePolicy, BackgroundPolicy, ColorPolicy

# Bản vá: toạ độ trong viewport đã là mm giấy, không nhân mẫu nét thêm lần nữa.
pipeline.RenderPipeline2d.get_vp_ltype_scale = lambda self: 1.0

MM = 1 / 25.4


def paper_size(layout):
    d = layout.dxf_layout.dxf
    w, h = d.get("paper_width", 420.0), d.get("paper_height", 297.0)
    if d.get("plot_rotation", 0) in (1, 3):
        w, h = h, w
    return w, h


def render(src, dst, names=None):
    doc = ezdxf.readfile(src)
    cfg = Configuration(line_policy=LinePolicy.ACCURATE,
                        background_policy=BackgroundPolicy.WHITE,
                        color_policy=ColorPolicy.COLOR)
    layouts = [doc.layouts.get(n) for n in (names or doc.layouts.names_in_taborder()) if n != "Model"]
    with PdfPages(dst) as pdf:
        for lay in layouts:
            w, h = paper_size(lay)
            fig = plt.figure(figsize=(w * MM, h * MM))
            ax = fig.add_axes([0, 0, 1, 1])
            ctx = RenderContext(doc)
            noplot = {l.dxf.name.lower() for l in doc.layers if not l.dxf.get("plot", 1)}

            def hide_noplot(layers):                 # layer không in (plot = 0) không hiện trên PDF
                for props in layers:
                    if props.layer.lower() in noplot:
                        props.is_visible = False
            ctx.set_layer_properties_override(hide_noplot)
            ctx.set_current_layout(lay)
            Frontend(ctx, MatplotlibBackend(ax), config=cfg).draw_layout(lay, finalize=False)
            lmin, lmax = lay.dxf_layout.dxf.get("limmin", (0, 0)), lay.dxf_layout.dxf.get("limmax", (w, h))
            ax.set_xlim(lmin[0], lmin[0] + w)
            ax.set_ylim(lmin[1], lmin[1] + h)
            ax.set_aspect("equal")
            ax.axis("off")
            pdf.savefig(fig)
            plt.close(fig)
            print("page", lay.name, f"{w:.0f}x{h:.0f} mm")


if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2], sys.argv[3:] or None)
