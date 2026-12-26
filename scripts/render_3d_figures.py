"""Render the 3D figures used in the presentation and README.

The two-moons figures are recomputed here. The sensitivity and hidden-subgroup
bar heights are the results of notebooks/DBSCAN_Steel_Plates.ipynb (cells 9 and 12),
typed in below. Output goes to the figures/ folder.
Run:  python scripts/render_3d_figures.py
"""
import os
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LightSource, LinearSegmentedColormap
from PIL import Image
from sklearn.datasets import make_moons
from sklearn.cluster import DBSCAN
from scipy.stats import gaussian_kde

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures'))

BG = '#1B2631'
ORANGE, TEAL, RED, LIGHT = '#E8702A', '#2EC4D6', '#FF5A4E', '#DCE3EA'
CMAP = LinearSegmentedColormap.from_list('steel', ['#1B2631', '#1F3A4D', '#1F7A8C', '#E8702A', '#FFD39A'])
plt.rcParams.update({'font.family': 'DejaVu Sans', 'text.color': LIGHT, 'axes.labelcolor': LIGHT,
                     'xtick.color': LIGHT, 'ytick.color': LIGHT})


def crop(path, pad=24, aspect=None):
    im = Image.open(path).convert('RGB')
    a = np.asarray(im).astype(int)
    bg = a[2, 2]
    m = np.abs(a - bg).sum(2) > 22
    ys, xs = np.where(m)
    x0, x1, y0, y1 = xs.min() - pad, xs.max() + pad, ys.min() - pad, ys.max() + pad
    if aspect:  # grow box (never shrink) to requested w/h ratio
        w, h = x1 - x0, y1 - y0
        if w / h < aspect:
            dw = int(h * aspect - w) // 2; x0 -= dw; x1 += dw
        else:
            dh = int(w / aspect - h) // 2; y0 -= dh; y1 += dh
    canvas = Image.new('RGB', (x1 - x0, y1 - y0), tuple(bg))
    canvas.paste(im.crop((max(x0, 0), max(y0, 0), min(x1, im.width), min(y1, im.height))),
                 (max(-x0, 0), max(-y0, 0)))
    canvas.save(path)
    print(path, canvas.size)


def fig3d(size):
    fig = plt.figure(figsize=size, dpi=200, facecolor=BG)
    ax = fig.add_subplot(111, projection='3d', facecolor=BG, computed_zorder=False)
    return fig, ax


# ---------- moons data (same as notebook) ----------
np.random.seed(42)
Xm, ym = make_moons(n_samples=400, noise=0.06, random_state=42)
X = np.vstack([Xm, np.random.uniform(low=[-1.5, -1.0], high=[2.5, 1.5], size=(30, 2))])
lab = DBSCAN(eps=0.15, min_samples=5).fit(X).labels_
kde = gaussian_kde(X.T, bw_method=0.16)
xx, yy = np.meshgrid(np.linspace(-1.7, 2.7, 280), np.linspace(-1.2, 1.7, 210))
zz = kde(np.vstack([xx.ravel(), yy.ravel()])).reshape(xx.shape)


def landscape(fname, elev, azim, aspect):
    rgb = LightSource(azdeg=315, altdeg=40).shade(zz, cmap=CMAP, vert_exag=0.4, blend_mode='soft')
    fig, ax = fig3d((16, 9))
    ax.plot_surface(xx, yy, zz, facecolors=rgb, rstride=1, cstride=1, linewidth=0, antialiased=True, shade=False)
    zn = kde(X[lab == -1].T) + 0.01
    ax.scatter(X[lab == -1, 0], X[lab == -1, 1], zn, c=RED, s=46, depthshade=False, edgecolors='white', linewidths=0.7)
    ax.set_axis_off(); ax.view_init(elev=elev, azim=azim); ax.set_box_aspect((1.6, 1.05, 0.45))
    plt.subplots_adjust(0, 0, 1, 1)
    plt.savefig(fname, facecolor=BG); plt.close()
    crop(fname, aspect=aspect)


landscape('3d_density_landscape.png', 46, -70, 1.15)


# ---------- epsilon spheres ----------
rng = np.random.default_rng(3)
cl = rng.normal(0, 0.42, size=(26, 3)) + np.array([-0.35, 0, 0])
C = np.array([-0.3, 0.0, 0.0]); B = np.array([0.62, 0.15, 0.05]); Nn = np.array([3.4, -0.2, 1.3])
cl = cl[np.linalg.norm(cl - B, axis=1) > 0.72]  # keep border point sparse
r = 0.75
u, v = np.mgrid[0:2 * np.pi:60j, 0:np.pi:30j]
sx, sy, sz = np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)
fig, ax = fig3d((11, 9))
for P, col in [(C, ORANGE), (B, TEAL), (Nn, RED)]:
    ax.plot_surface(P[0] + r * sx, P[1] + r * sy, P[2] + r * sz, color=col, alpha=0.13, linewidth=0, shade=True)
    ax.plot_wireframe(P[0] + r * sx, P[1] + r * sy, P[2] + r * sz, color=col, alpha=0.18, linewidth=0.4, rstride=6, cstride=6)
ax.scatter(cl[:, 0], cl[:, 1], cl[:, 2], c='#F2B48C', s=55, depthshade=False, edgecolors='none')
for P, col in [(C, ORANGE), (B, TEAL), (Nn, RED)]:
    ax.scatter(*P, c=col, s=260, depthshade=False, edgecolors='white', linewidths=1.4)
ax.set_axis_off(); ax.view_init(elev=14, azim=-82); ax.set_box_aspect((1.9, 1, 1.1))
ax.set_xlim(-1.4, 4.3); ax.set_ylim(-1.6, 1.4); ax.set_zlim(-1.2, 2.2)
plt.subplots_adjust(0, 0, 1, 1); plt.savefig('3d_epsilon_spheres.png', facecolor=BG); plt.close()
crop('3d_epsilon_spheres.png', aspect=1.6)

# ---------- PCA concept ----------
rng = np.random.default_rng(7)
n = 320
lat_ = rng.normal(size=(n, 2)) * np.array([1.6, 0.8])
basis = np.array([[0.8, 0.5, 0.33], [-0.45, 0.82, -0.35]])
basis = basis / np.linalg.norm(basis, axis=1, keepdims=True)
normal = np.cross(basis[0], basis[1]); normal /= np.linalg.norm(normal)
P = lat_ @ basis + rng.normal(0, 0.28, size=(n, 1)) * normal
proj = P - np.outer(P @ normal, normal)
fig, ax = fig3d((12, 9))
g = np.linspace(-3.6, 3.6, 2); a_, b_ = np.meshgrid(g, g * 0.6)
plane = a_[..., None] * basis[0] + b_[..., None] * basis[1]
ax.plot_surface(plane[..., 0], plane[..., 1], plane[..., 2], color=TEAL, alpha=0.16, linewidth=0)
for i in range(0, n, 7):
    ax.plot([P[i, 0], proj[i, 0]], [P[i, 1], proj[i, 1]], [P[i, 2], proj[i, 2]], color='#8FA3B5', lw=0.6, alpha=0.7)
ax.scatter(proj[:, 0], proj[:, 1], proj[:, 2], c=TEAL, s=8, depthshade=False, alpha=0.9)
ax.scatter(P[:, 0], P[:, 1], P[:, 2], c=ORANGE, s=16, depthshade=False, alpha=0.95)
for vec, name in [(basis[0] * 3.3, 'PC1'), (basis[1] * 1.9, 'PC2')]:
    ax.quiver(0, 0, 0, *vec, color='white', lw=2.2, arrow_length_ratio=0.12)
    off = np.array([0, 0, 0.35]) if name == 'PC1' else np.array([0.2, 0, -0.7])
    ax.text(*(vec * 1.12 + off), name, color='white', fontsize=17, fontweight='bold')
ax.set_axis_off(); ax.view_init(elev=26, azim=-28); ax.set_box_aspect((1.2, 1, 0.8))
plt.subplots_adjust(0, 0, 1, 1); plt.savefig('3d_pca_concept.png', facecolor=BG); plt.close()
crop('3d_pca_concept.png', aspect=1.6)


# ---------- 3D bars helper ----------
def bars3d(fname, xs_lab, ys_lab, Z, colors, xlabel, ylabel, zlabel, fmt, elev, azim, size, zmax=None):
    fig, ax = fig3d(size)
    nx, ny = len(xs_lab), len(ys_lab)
    order = sorted([(i, j) for i in range(nx) for j in range(ny)], key=lambda t: (t[1], -t[0]) if azim > -90 else (-t[1], t[0]))
    for i, j in order:
        z = Z[i][j]
        if z <= 0:
            continue
        ax.bar3d(i - 0.32, j - 0.32, 0, 0.64, 0.64, z, color=colors[i][j], shade=True, edgecolor='#0E1621', linewidth=0.3)
        ax.text(i, j, z + (zmax or max(map(max, Z))) * 0.04, fmt(z), ha='center', fontsize=12, color='white', fontweight='bold')
    ax.set_xticks(range(nx)); ax.set_xticklabels(xs_lab, fontsize=11)
    ax.set_yticks(range(ny)); ax.set_yticklabels(ys_lab, fontsize=11)
    ax.set_xlabel(xlabel, fontsize=13, labelpad=14); ax.set_ylabel(ylabel, fontsize=13, labelpad=12)
    ax.set_zlabel(zlabel, fontsize=13, labelpad=8)
    if zmax: ax.set_zlim(0, zmax)
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.set_pane_color((0.13, 0.18, 0.24, 1.0)); axis._axinfo['grid']['color'] = (0.35, 0.42, 0.5, 0.5)
    ax.view_init(elev=elev, azim=azim)
    plt.subplots_adjust(0, 0, 1, 1); plt.savefig(fname, facecolor=BG); plt.close()
    crop(fname, aspect=size[0] / size[1])


# sensitivity: noise % (eps x MinPts) — real numbers from the run
eps_l = ['1.72', '2.30', '2.87', '3.44', '4.30']
mp_l = ['6', '10', '20']
noise = [[2.3, 3.3, 7.2], [0.5, 1.1, 2.5], [0.3, 0.4, 0.5], [0.2, 0.2, 0.3], [0.1, 0.1, 0.1]]
cols = [[ORANGE if (i == 2 and j == 1) else ('#1F7A8C' if i else '#4FB3C4') for j in range(3)] for i in range(5)]
bars3d('3d_sensitivity_noise.png', eps_l, mp_l, noise, cols, 'eps', 'MinPts', 'Noise %', lambda v: f'{v:.1f}', 26, -58, (12, 9), zmax=8)

# subgroup composition at eps = 1.72 (clusters 1, 2 and noise; cluster 0 = 1848 plates shown in text)
faults = ['Bumps', 'Dirtiness', 'K_Scratch', 'Other', 'Pastry', 'Stains', 'Z_Scratch']
grp = ['Cluster 1', 'Cluster 2', 'Noise']
cnt = {'Cluster 1': [0, 0, 13, 0, 0, 0, 0], 'Cluster 2': [5, 0, 0, 9, 1, 0, 0], 'Noise': [4, 1, 16, 32, 8, 0, 4]}
Z = [[cnt[g][f] for g in grp] for f in range(7)]
cols = [[(ORANGE if (g == 'Cluster 1') else ('#4FB3C4' if g == 'Cluster 2' else '#7F8C8D')) for g in grp] for f in range(7)]
bars3d('3d_hidden_subgroup.png', faults, grp, Z, cols, '', '', 'Plates', lambda v: f'{int(v)}', 26, -122, (13, 9), zmax=34)
