"""Independent geometric/topological verification of the exported binary STL.

This script does not trust the modeling process or its recorded counts. It parses
dome.stl directly, welds identical float32 vertices, checks the manifold and
orientation invariants, tests non-adjacent triangles for intersection, measures
radial wall intersections on the actual exported facets, and draws a radial
cross-section from the STL. Outputs: stl_validation.json, wall_thickness_samples.csv,
dome_section_radial.png.
"""
from __future__ import annotations

from collections import Counter, defaultdict
import csv
import json
import math
from pathlib import Path
import struct

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
import numpy as np
from scipy.spatial import cKDTree

HERE = Path(__file__).resolve().parent
STL = HERE / "dome.stl"
R_OUT_NOM = 35.0
R_IN_NOM = 33.5
WALL_NOM = R_OUT_NOM - R_IN_NOM


def load_binary_stl(path: Path):
    raw = path.read_bytes()
    if len(raw) < 84:
        raise ValueError("STL shorter than 84-byte header")
    header = raw[:80].rstrip(b"\x00").decode("ascii", errors="replace")
    count = struct.unpack_from("<I", raw, 80)[0]
    expected = 84 + 50 * count
    if len(raw) != expected:
        raise ValueError(f"Not a standard binary STL: bytes={len(raw)}, expected={expected}, triangles={count}")
    dtype = np.dtype([("normal", "<f4", (3,)), ("vertices", "<f4", (3, 3)), ("attribute", "<u2")])
    if dtype.itemsize != 50:
        raise RuntimeError("Unexpected STL record dtype size")
    records = np.frombuffer(raw, dtype=dtype, count=count, offset=84)
    return raw, header, count, records


raw, header, declared_count, records = load_binary_stl(STL)
tri_float = records["vertices"].astype(np.float32)
flat = tri_float.reshape(-1, 3)
vertices, inverse = np.unique(flat, axis=0, return_inverse=True)
V = vertices.astype(np.float64)
faces = inverse.reshape(-1, 3).astype(np.int64)
F = len(faces)
assert declared_count == F
triangles = V[faces]

# ----------------------------------------------------------------------------
# Basic triangle quality, orientation, and topology.
# ----------------------------------------------------------------------------
e01 = triangles[:, 1] - triangles[:, 0]
e12 = triangles[:, 2] - triangles[:, 1]
e20 = triangles[:, 0] - triangles[:, 2]
face_cross = np.cross(e01, -e20)
face_cross_norm = np.linalg.norm(face_cross, axis=1)
face_area = 0.5 * face_cross_norm
face_normal = face_cross / face_cross_norm[:, None]
stored_normal = records["normal"].astype(np.float64)
stored_norm_len = np.linalg.norm(stored_normal, axis=1)
normal_align = np.einsum("ij,ij->i", face_normal, stored_normal / stored_norm_len[:, None])

directed_edges = []
for a, b in ((0, 1), (1, 2), (2, 0)):
    directed_edges.append(np.column_stack((faces[:, a], faces[:, b])))
directed_edges = np.vstack(directed_edges)
undirected = np.sort(directed_edges, axis=1)
unique_edges, edge_counts = np.unique(undirected, axis=0, return_counts=True)
directed_counts = Counter(map(tuple, directed_edges.tolist()))

# One traversal in each direction for every shared edge proves consistent orientability.
opposite_oriented_pairs = 0
same_oriented_pairs = 0
for a, b in unique_edges:
    forward = directed_counts.get((int(a), int(b)), 0)
    reverse = directed_counts.get((int(b), int(a)), 0)
    if forward == 1 and reverse == 1:
        opposite_oriented_pairs += 1
    elif forward + reverse > 0:
        same_oriented_pairs += 1

# Connected components (vertex graph; every triangle has three distinct vertices).
parent = np.arange(V.shape[0], dtype=np.int64)
size = np.ones(V.shape[0], dtype=np.int64)


def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x


def union(a, b):
    ra, rb = find(int(a)), find(int(b))
    if ra == rb:
        return
    if size[ra] < size[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    size[ra] += size[rb]


for a, b in unique_edges:
    union(a, b)
component_ids = {find(i) for i in range(V.shape[0])}
components = len(component_ids)
E = len(unique_edges)
euler_characteristic = V.shape[0] - E + F
genus_times_two = 2 * components - euler_characteristic
genus = genus_times_two // 2 if genus_times_two % 2 == 0 else None

# Every vertex link must be one cycle. In a closed 2-manifold link graph of a
# vertex v has the same number of nodes and edges and is connected.
vertex_neighbors = defaultdict(set)
for a, b in unique_edges:
    vertex_neighbors[int(a)].add(int(b))
    vertex_neighbors[int(b)].add(int(a))
nonmanifold_vertices = 0
incident_faces_by_vertex = [[] for _ in range(V.shape[0])]
for triangle_index, tri in enumerate(faces):
    for vertex in tri:
        incident_faces_by_vertex[int(vertex)].append(triangle_index)
for v in range(V.shape[0]):
    neigh = vertex_neighbors[v]
    if not neigh:
        nonmanifold_vertices += 1
        continue
    # Build adjacency among neighbors linked by a triangle incident to v.
    link = {n: set() for n in neigh}
    for triangle_index in incident_faces_by_vertex[v]:
        tri = faces[triangle_index]
        other = [int(x) for x in tri if int(x) != v]
        if len(other) != 2:
            nonmanifold_vertices += 1
            continue
        a, b = other
        link[a].add(b)
        link[b].add(a)
    link_edges = sum(len(x) for x in link.values()) // 2
    seen = set()
    stack = [next(iter(neigh))]
    while stack:
        x = stack.pop()
        if x in seen:
            continue
        seen.add(x)
        stack.extend(link[x] - seen)
    if len(seen) != len(neigh) or link_edges != len(neigh):
        nonmanifold_vertices += 1

# Signed volume of material between outward-oriented outer surface and inward-
# oriented cavity surface. Origin can be any point for a closed oriented mesh.
signed_tet_vol = np.einsum("ij,ij->i", triangles[:, 0], np.cross(triangles[:, 1], triangles[:, 2])) / 6.0
signed_volume = float(np.sum(signed_tet_vol))

# ----------------------------------------------------------------------------
# Non-adjacent triangle intersection test: bounding-sphere broad phase + exact
# separating-axis test (11 candidate axes for two triangles). Adjacent pairs
# sharing a vertex are legitimate manifold neighbors and are excluded.
# ----------------------------------------------------------------------------
centers = np.mean(triangles, axis=1)
circum_radius = np.max(np.linalg.norm(triangles - centers[:, None, :], axis=2), axis=1)
max_pair_radius = 2.0 * float(np.max(circum_radius)) + 1e-7
pair_indices = cKDTree(centers).query_pairs(max_pair_radius, output_type="ndarray")
bmin = np.min(triangles, axis=1)
bmax = np.max(triangles, axis=1)
tol_bbox = 1e-9
keep = np.all(bmin[pair_indices[:, 0]] <= bmax[pair_indices[:, 1]] + tol_bbox, axis=1)
keep &= np.all(bmin[pair_indices[:, 1]] <= bmax[pair_indices[:, 0]] + tol_bbox, axis=1)
pairs = pair_indices[keep]

# Remove triangle pairs that share any welded vertex.
fi = faces[pairs[:, 0]]
fj = faces[pairs[:, 1]]
shares_vertex = np.any(fi[:, :, None] == fj[:, None, :], axis=(1, 2))
pairs = pairs[~shares_vertex]

# SAT for triangles. A closed intersection/touch has no strictly separating axis.
tri_i = triangles[pairs[:, 0]]
tri_j = triangles[pairs[:, 1]]
edge_i = np.stack((tri_i[:, 1] - tri_i[:, 0], tri_i[:, 2] - tri_i[:, 1], tri_i[:, 0] - tri_i[:, 2]), axis=1)
edge_j = np.stack((tri_j[:, 1] - tri_j[:, 0], tri_j[:, 2] - tri_j[:, 1], tri_j[:, 0] - tri_j[:, 2]), axis=1)
norm_i = np.cross(edge_i[:, 0], edge_i[:, 1])
norm_j = np.cross(edge_j[:, 0], edge_j[:, 1])
axes = [norm_i, norm_j]
for a in range(3):
    for b in range(3):
        axes.append(np.cross(edge_i[:, a], edge_j[:, b]))
# The nine edge-edge cross products above are complete for non-coplanar
# triangles, while coplanar triangles additionally require in-plane normals
# to their own edges (2-D polygon SAT). Adding these axes is harmless for
# non-coplanar pairs and makes the coplanar case exact as well.
for a in range(3):
    axes.append(np.cross(edge_i[:, a], norm_i))
    axes.append(np.cross(edge_j[:, a], norm_j))

intersects = np.ones(len(pairs), dtype=bool)
sat_tol = 1e-9
for axis in axes:
    length = np.linalg.norm(axis, axis=1)
    valid = length > 1e-14
    if not np.any(valid):
        continue
    u = np.zeros_like(axis)
    u[valid] = axis[valid] / length[valid, None]
    ip = np.einsum("nkj,nj->nk", tri_i, u)
    jp = np.einsum("nkj,nj->nk", tri_j, u)
    gap = np.maximum(ip.min(axis=1), jp.min(axis=1)) - np.minimum(ip.max(axis=1), jp.max(axis=1))
    separated = valid & (gap > sat_tol)
    intersects &= ~separated
intersection_count = int(np.count_nonzero(intersects))

# ----------------------------------------------------------------------------
# Actual facet radii and ray intersections through the exported wall.
# ----------------------------------------------------------------------------
radii = np.linalg.norm(V, axis=1)
mid_radius = 0.5 * (R_OUT_NOM + R_IN_NOM)
outer_vertex_mask = radii > mid_radius
inner_vertex_mask = radii < mid_radius


def ray_hits(direction):
    d = np.asarray(direction, dtype=np.float64)
    d = d / np.linalg.norm(d)
    v0 = triangles[:, 0]
    # Moller-Trumbore for rays from the origin.
    pvec = np.cross(d, -e20)
    det = np.einsum("ij,ij->i", e01, pvec)
    valid = np.abs(det) > 1e-13
    inv_det = np.zeros_like(det)
    inv_det[valid] = 1.0 / det[valid]
    tvec = -v0
    u = np.einsum("ij,ij->i", tvec, pvec) * inv_det
    qvec = np.cross(tvec, e01)
    v = np.einsum("ij,ij->i", d[None, :], qvec) * inv_det
    t = np.einsum("ij,ij->i", -e20, qvec) * inv_det
    tol = 1e-9
    mask = valid & (u >= -tol) & (v >= -tol) & (u + v <= 1.0 + tol) & (t > 0.0)
    hits = np.sort(t[mask])
    unique = []
    for value in hits:
        if not unique or abs(float(value) - unique[-1]) > 1e-4:
            unique.append(float(value))
    return unique


def direction(theta_deg, phi_deg):
    th, ph = math.radians(theta_deg), math.radians(phi_deg)
    return np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])


samples = []


def add_sample(category, theta, phi):
    hits = ray_hits(direction(theta, phi))
    if len(hits) != 2:
        raise RuntimeError(f"Expected two shell intersections at theta={theta}, phi={phi}; got {hits}")
    r_in, r_out = hits
    samples.append({"category": category, "theta_deg": float(theta), "phi_deg": float(phi), "inner_hit_radius_mm": r_in, "outer_hit_radius_mm": r_out, "radial_gap_mm": r_out - r_in})


add_sample("apex", 0.0, 0.0)
add_sample("bottom_rim_at_vertex_azimuth", 90.0, 0.0)
add_sample("bottom_rim_between_vertex_azimuths", 90.0, 1.875)
for theta in (24.375, 46.875, 69.375):
    add_sample("interior_latitude", theta, 1.875)

# Dense mid-facet sample: 24 polar bands x 24 longitudes + equator mid-edges.
all_gaps = [s["radial_gap_mm"] for s in samples[:4]]  # include apex + representative rim/latitude checks
inner_hits_all = [s["inner_hit_radius_mm"] for s in samples]
outer_hits_all = [s["outer_hit_radius_mm"] for s in samples]
dense_count = 0
for k in range(24):
    theta = 1.875 + 3.75 * k
    for j in range(24):
        phi = 1.875 + 15.0 * j
        hits = ray_hits(direction(theta, phi))
        if len(hits) != 2:
            raise RuntimeError(f"Dense ray failed at theta={theta}, phi={phi}: {hits}")
        inner_hits_all.append(hits[0]); outer_hits_all.append(hits[1]); all_gaps.append(hits[1] - hits[0]); dense_count += 1
for j in range(96):
    phi = 1.875 + 3.75 * j
    hits = ray_hits(direction(90.0, phi))
    if len(hits) != 2:
        raise RuntimeError(f"Equator ray failed at phi={phi}: {hits}")
    inner_hits_all.append(hits[0]); outer_hits_all.append(hits[1]); all_gaps.append(hits[1] - hits[0]); dense_count += 1

gaps = np.asarray(all_gaps)
with (HERE / "wall_thickness_samples.csv").open("w", newline="", encoding="utf-8-sig") as handle:
    writer = csv.DictWriter(handle, fieldnames=list(samples[0]))
    writer.writeheader()
    for row in samples:
        writer.writerow({k: (f"{v:.8f}" if isinstance(v, float) else v) for k, v in row.items()})

# ----------------------------------------------------------------------------
# Slice actual exported triangles with the radial symmetry plane y=0 and draw.
# ----------------------------------------------------------------------------
slice_y = 0.0
slice_tol = 1e-9
segments = []
segment_keys = set()
for tri in triangles:
    pts = []
    d = tri[:, 1] - slice_y
    for a, b in ((0, 1), (1, 2), (2, 0)):
        da, db = d[a], d[b]
        if abs(da) <= slice_tol:
            pts.append(tri[a])
        if abs(db) <= slice_tol:
            pts.append(tri[b])
        if da * db < -slice_tol * slice_tol:
            t = da / (da - db)
            pts.append(tri[a] + t * (tri[b] - tri[a]))
    if len(pts) < 2:
        continue
    # Unique plane intersection points within this triangle.
    uniq = []
    for p in pts:
        if not any(np.linalg.norm(p - q) < 1e-6 for q in uniq):
            uniq.append(p)
    if len(uniq) < 2:
        continue
    best = (0.0, None, None)
    for i in range(len(uniq)):
        for j in range(i + 1, len(uniq)):
            dist = float(np.linalg.norm(uniq[i] - uniq[j]))
            if dist > best[0]:
                best = (dist, uniq[i], uniq[j])
    if best[0] < 1e-8:
        continue
    p, q = best[1], best[2]
    a2 = (float(p[0]), float(p[2])); b2 = (float(q[0]), float(q[2]))
    ka = (round(a2[0] / 1e-5), round(a2[1] / 1e-5))
    kb = (round(b2[0] / 1e-5), round(b2[1] / 1e-5))
    key = tuple(sorted((ka, kb)))
    if key in segment_keys:
        continue
    segment_keys.add(key)
    segments.append((a2, b2))

outer_segments, inner_segments, rim_segments, other_segments = [], [], [], []
for a, b in segments:
    rmid = 0.5 * (math.hypot(*a) + math.hypot(*b))
    zmid = 0.5 * (a[1] + b[1])
    if abs(a[1]) < 1e-4 and abs(b[1]) < 1e-4 and abs(math.hypot(*a) - math.hypot(*b)) > 0.1:
        rim_segments.append((a, b))
    elif rmid > mid_radius:
        outer_segments.append((a, b))
    elif rmid < mid_radius:
        inner_segments.append((a, b))
    else:
        other_segments.append((a, b))

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10})
fig = plt.figure(figsize=(11.2, 9.0), constrained_layout=True)
gs = fig.add_gridspec(2, 2, height_ratios=[1.65, 1.0])
ax = fig.add_subplot(gs[0, :])


def draw_scene(target, lw_outer=2.2, lw_inner=2.2, lw_rim=2.8):
    for segs, color, lw in ((outer_segments, "#1565c0", lw_outer), (inner_segments, "#00897b", lw_inner), (rim_segments, "#ef6c00", lw_rim), (other_segments, "#777777", 1.6)):
        if segs:
            target.add_collection(LineCollection(segs, colors=color, linewidths=lw, capstyle="round"))


draw_scene(ax)
ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-37.5, 37.5); ax.set_ylim(-2.5, 38.0)
ax.set_xlabel("x (mm)"); ax.set_ylabel("z (mm)")
ax.grid(True, alpha=0.25)
ax.set_title("Radial cross-section y = 0 reconstructed from exported dome.stl", fontsize=13, fontweight="bold")
ax.text(0, -2.05, "Bottom opening / planar annular rim at z = 0", ha="center", va="center", fontsize=9.5, color="#8a4500", bbox={"facecolor": "#fff6e8", "edgecolor": "#f2c58f", "pad": 3})
ax.annotate("outer spherical surface", xy=(-24.5, 24.7), xytext=(-34, 33.5), arrowprops={"arrowstyle": "->", "color": "#1565c0"}, color="#1565c0", fontsize=9.4)
ax.annotate("inner cavity surface", xy=(-16, 29.2), xytext=(10, 31.5), arrowprops={"arrowstyle": "->", "color": "#00796b"}, color="#00796b", fontsize=9.4)

apex = next(s for s in samples if s["category"] == "apex")
rim_a = next(s for s in samples if s["category"] == "bottom_rim_at_vertex_azimuth")
rim_b = next(s for s in samples if s["category"] == "bottom_rim_between_vertex_azimuths")
ax_apex = fig.add_subplot(gs[1, 0])
draw_scene(ax_apex, 2.5, 2.5, 2.8)
ax_apex.set_aspect("equal", adjustable="box"); ax_apex.set_xlim(-8, 8); ax_apex.set_ylim(32.0, 36.0)
ax_apex.set_xlabel("x (mm)"); ax_apex.set_ylabel("z (mm)"); ax_apex.grid(True, alpha=0.25)
ax_apex.set_title("Apex zoom: inner / outer facets", fontsize=11, fontweight="bold")
ax_apex.annotate("", xy=(0, apex["outer_hit_radius_mm"]), xytext=(0, apex["inner_hit_radius_mm"]), arrowprops={"arrowstyle": "<->", "color": "#b3261e", "lw": 1.4})
ax_apex.text(0.45, apex["inner_hit_radius_mm"] + 0.5 * apex["radial_gap_mm"], f"{apex['radial_gap_mm']:.4f} mm", color="#b3261e", fontsize=9.5, va="center", bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.88, "pad": 1})

ax_rim = fig.add_subplot(gs[1, 1])
draw_scene(ax_rim, 2.7, 2.7, 3.2)
ax_rim.set_aspect("equal", adjustable="box"); ax_rim.set_xlim(32.7, 35.4); ax_rim.set_ylim(-0.9, 1.8)
ax_rim.set_xlabel("x (mm)"); ax_rim.set_ylabel("z (mm)"); ax_rim.grid(True, alpha=0.25)
ax_rim.set_title("Bottom-rim zoom: annular end face", fontsize=11, fontweight="bold")
y_arrow = 0.65
ax_rim.annotate("", xy=(R_OUT_NOM, y_arrow), xytext=(R_IN_NOM, y_arrow), arrowprops={"arrowstyle": "<->", "color": "#b3261e", "lw": 1.4})
ax_rim.text(R_IN_NOM + 0.75, y_arrow + 0.18, f"nominal {WALL_NOM:.1f} mm", ha="center", color="#b3261e", fontsize=9.2, bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.88, "pad": 1})

legend_items = [Line2D([0], [0], color="#1565c0", lw=2.4, label="outer mesh surface"), Line2D([0], [0], color="#00897b", lw=2.4, label="inner cavity surface"), Line2D([0], [0], color="#ef6c00", lw=2.8, label="bottom annular rim")]
fig.legend(handles=legend_items, loc="lower center", ncol=3, frameon=True, bbox_to_anchor=(0.5, -0.035), fontsize=9.5)
fig.suptitle("Sculta Radome — Wall / Cavity Cross-Section Evidence", fontsize=14.5, fontweight="bold")
fig.savefig(HERE / "dome_section_radial.png", dpi=220, bbox_inches="tight", facecolor="white")
plt.close(fig)

# ----------------------------------------------------------------------------
# Machine-readable validation record.
# ----------------------------------------------------------------------------
analytic_volume = (2.0 / 3.0) * math.pi * (R_OUT_NOM**3 - R_IN_NOM**3)
analytic_wall_area = 2.0 * math.pi * (R_OUT_NOM**2 + R_IN_NOM**2) + math.pi * (R_OUT_NOM**2 - R_IN_NOM**2)
report = {
    "file": {"name": STL.name, "format": "binary STL", "header": header, "bytes": len(raw), "bytes_expected_from_count": 84 + 50 * declared_count, "sha256_recorded_in_model_card": True},
    "mesh": {
        "triangles": F, "triangle_vertex_records": int(flat.shape[0]), "welded_vertices": int(V.shape[0]), "unique_undirected_edges": E,
        "bbox_min_mm": V.min(axis=0).tolist(), "bbox_max_mm": V.max(axis=0).tolist(), "size_mm": (V.max(axis=0) - V.min(axis=0)).tolist(),
        "stored_normals_unit_length_range": [float(stored_norm_len.min()), float(stored_norm_len.max())], "stored_vs_geometric_normal_min_dot": float(normal_align.min()),
        "degenerate_triangles_area_le_1e_12": int(np.count_nonzero(face_area <= 1e-12)),
        "triangle_area_mm2_min_median_max": [float(face_area.min()), float(np.median(face_area)), float(face_area.max())],
        "surface_area_mm2": float(face_area.sum()), "analytic_surface_area_mm2": analytic_wall_area,
    },
    "topology": {
        "connected_components": components, "all_vertices_connected": components == 1,
        "boundary_edges": int(np.count_nonzero(edge_counts == 1)), "normal_manifold_edges_count2": int(np.count_nonzero(edge_counts == 2)), "nonmanifold_edges_count_gt2": int(np.count_nonzero(edge_counts > 2)),
        "edges_with_opposite_orientations": opposite_oriented_pairs, "edges_with_inconsistent_orientation": same_oriented_pairs, "nonmanifold_vertices": int(nonmanifold_vertices),
        "euler_characteristic_V_minus_E_plus_F": int(euler_characteristic), "genus": genus,
        "watertight": bool(components == 1 and np.all(edge_counts == 2) and same_oriented_pairs == 0 and nonmanifold_vertices == 0),
        "duplicate_undirected_triangles": int(F - len(np.unique(np.sort(faces, axis=1), axis=0))),
    },
    "orientation_and_volume": {
        "signed_volume_mm3": signed_volume, "positive_volume": bool(signed_volume > 0),
        "analytic_smooth_hemispherical_shell_volume_mm3": analytic_volume, "mesh_to_smooth_volume_ratio": signed_volume / analytic_volume,
        "signed_volume_relative_difference_percent": 100.0 * (signed_volume - analytic_volume) / analytic_volume,
    },
    "self_intersection": {
        "method": "cKDTree bounding-sphere broad phase; AABB filter; separating-axis test on every non-adjacent candidate pair (two face normals, nine edge-edge cross products, and six in-plane edge normals for exact coplanar handling); pairs sharing a welded vertex excluded as valid manifold neighbors",
        "broad_phase_radius_mm": max_pair_radius, "bounding_sphere_candidates": int(len(pair_indices)), "after_aabb_and_shared_vertex_filter": int(len(pairs)), "intersecting_nonadjacent_triangle_pairs": intersection_count,
    },
    "vertices_by_radius": {
        "outer_count": int(np.count_nonzero(outer_vertex_mask)), "inner_count": int(np.count_nonzero(inner_vertex_mask)),
        "outer_radius_min_max_mm": [float(radii[outer_vertex_mask].min()), float(radii[outer_vertex_mask].max())],
        "inner_radius_min_max_mm": [float(radii[inner_vertex_mask].min()), float(radii[inner_vertex_mask].max())],
    },
    "wall_thickness_from_exported_facets": {
        "method": "Moller-Trumbore intersections of rays from the cavity origin with the exported surface triangles; two positive hits per ray are inner and outer surfaces",
        "dense_ray_count": dense_count, "rays_with_exactly_two_hits": dense_count + len(samples),
        "inner_hit_radius_min_max_mm": [float(min(inner_hits_all)), float(max(inner_hits_all))], "outer_hit_radius_min_max_mm": [float(min(outer_hits_all)), float(max(outer_hits_all))],
        "radial_gap_min_mm": float(gaps.min()), "radial_gap_p05_mm": float(np.percentile(gaps, 5)), "radial_gap_median_mm": float(np.median(gaps)), "radial_gap_p95_mm": float(np.percentile(gaps, 95)), "radial_gap_max_mm": float(gaps.max()),
        "max_abs_deviation_from_nominal_1p5_mm": float(np.max(np.abs(gaps - WALL_NOM))),
        "selected_samples": samples,
    },
    "radial_section_from_exported_mesh": {"plane": "y=0 mm", "unique_segments": len(segments), "outer_segments": len(outer_segments), "inner_segments": len(inner_segments), "bottom_rim_segments": len(rim_segments), "other_segments": len(other_segments), "image": "dome_section_radial.png"},
}
(HERE / "stl_validation.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps({"mesh": report["mesh"], "topology": report["topology"], "volume": report["orientation_and_volume"], "self_intersection": report["self_intersection"], "wall": {k: v for k, v in report["wall_thickness_from_exported_facets"].items() if k != "selected_samples"}, "section": report["radial_section_from_exported_mesh"]}, ensure_ascii=False, indent=2))
