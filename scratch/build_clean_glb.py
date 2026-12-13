import os
import struct
import numpy as np
import pymeshlab
import pygltflib

# 1. Load original GLB in MeshLab and decimate with texture preservation
ms = pymeshlab.MeshSet()
ms.load_new_mesh('scratch/amrita_orig.glb')
print('Original:', ms.current_mesh().vertex_number(), 'verts,', ms.current_mesh().face_number(), 'faces')

ms.meshing_decimation_quadric_edge_collapse_with_texture(
    targetfacenum=150000,
    preserveboundary=True,
    preservenormal=True,
    planarquadric=True,
    qualitythr=0.35
)
# Recompute clean vertex normals after decimation
ms.compute_normal_per_vertex()

m = ms.current_mesh()
verts = m.vertex_matrix().astype(np.float32)       # (V, 3)
norms = m.vertex_normal_matrix().astype(np.float32) # (V, 3)
faces = m.face_matrix().astype(np.int32)           # (F, 3)
wedge_uv = m.wedge_tex_coord_matrix().astype(np.float32) # (F*3, 2)

# Flip V back from MeshLab convention to glTF convention
wedge_uv[:, 1] = 1.0 - wedge_uv[:, 1]

print('Decimated MeshLab:', verts.shape[0], 'verts,', faces.shape[0], 'faces')

# 2. Split vertices at UV seams so each unique (v_idx, u, v) gets its own glTF vertex
flat_v = faces.reshape(-1)  # (F*3,)
# Quantize UV slightly for deduplication key (1e-6 precision)
u_q = np.round(wedge_uv[:, 0] * 1e6).astype(np.int64)
v_q = np.round(wedge_uv[:, 1] * 1e6).astype(np.int64)

unique_map = {}
new_pos = []
new_norm = []
new_uv = []
new_indices = np.empty(flat_v.shape[0], dtype=np.uint32)

for i in range(flat_v.shape[0]):
    vi = int(flat_v[i])
    key = (vi, int(u_q[i]), int(v_q[i]))
    idx = unique_map.get(key)
    if idx is None:
        idx = len(new_pos)
        unique_map[key] = idx
        new_pos.append(verts[vi])
        new_norm.append(norms[vi])
        new_uv.append(wedge_uv[i])
    new_indices[i] = idx

pos_arr = np.array(new_pos, dtype=np.float32)
norm_arr = np.array(new_norm, dtype=np.float32)
uv_arr = np.array(new_uv, dtype=np.float32)

print('Split seam verts:', pos_arr.shape[0], 'faces:', len(new_indices) // 3)

# 3. Load original GLTF structure and replace geometry buffer views while preserving materials & images
gltf = pygltflib.GLTF2().load('scratch/amrita_orig.glb')
orig_blob = gltf.binary_blob()

# Extract original image bytes
image_bytes_list = []
for img in gltf.images:
    bv = gltf.bufferViews[img.bufferView]
    start = bv.byteOffset or 0
    end = start + bv.byteLength
    image_bytes_list.append(orig_blob[start:end])

# Build new binary blob: [images..., indices, pos, norm, uv] with 4-byte alignment
blob_parts = []
cur_offset = 0

def append_aligned(data_bytes):
    global cur_offset
    offset = cur_offset
    blob_parts.append(data_bytes)
    cur_offset += len(data_bytes)
    pad = (4 - (cur_offset % 4)) % 4
    if pad:
        blob_parts.append(b'\x00' * pad)
        cur_offset += pad
    return offset, len(data_bytes)

new_buffer_views = []

# Images first
for i, img in enumerate(gltf.images):
    off, blen = append_aligned(image_bytes_list[i])
    bv = pygltflib.BufferView(buffer=0, byteOffset=off, byteLength=blen)
    img.bufferView = len(new_buffer_views)
    new_buffer_views.append(bv)

# Indices
idx_bytes = new_indices.tobytes()
idx_off, idx_len = append_aligned(idx_bytes)
idx_bv_idx = len(new_buffer_views)
new_buffer_views.append(pygltflib.BufferView(
    buffer=0, byteOffset=idx_off, byteLength=idx_len, target=pygltflib.ELEMENT_ARRAY_BUFFER
))

# Positions
pos_bytes = pos_arr.tobytes()
pos_off, pos_len = append_aligned(pos_bytes)
pos_bv_idx = len(new_buffer_views)
new_buffer_views.append(pygltflib.BufferView(
    buffer=0, byteOffset=pos_off, byteLength=pos_len, target=pygltflib.ARRAY_BUFFER
))

# Normals
norm_bytes = norm_arr.tobytes()
norm_off, norm_len = append_aligned(norm_bytes)
norm_bv_idx = len(new_buffer_views)
new_buffer_views.append(pygltflib.BufferView(
    buffer=0, byteOffset=norm_off, byteLength=norm_len, target=pygltflib.ARRAY_BUFFER
))

# UVs
uv_bytes = uv_arr.tobytes()
uv_off, uv_len = append_aligned(uv_bytes)
uv_bv_idx = len(new_buffer_views)
new_buffer_views.append(pygltflib.BufferView(
    buffer=0, byteOffset=uv_off, byteLength=uv_len, target=pygltflib.ARRAY_BUFFER
))

# Accessors
new_accessors = [
    pygltflib.Accessor(
        bufferView=idx_bv_idx,
        byteOffset=0,
        componentType=pygltflib.UNSIGNED_INT,
        count=int(new_indices.shape[0]),
        type=pygltflib.SCALAR,
        min=[int(new_indices.min())],
        max=[int(new_indices.max())],
    ),
    pygltflib.Accessor(
        bufferView=pos_bv_idx,
        byteOffset=0,
        componentType=pygltflib.FLOAT,
        count=int(pos_arr.shape[0]),
        type=pygltflib.VEC3,
        min=pos_arr.min(axis=0).tolist(),
        max=pos_arr.max(axis=0).tolist(),
    ),
    pygltflib.Accessor(
        bufferView=norm_bv_idx,
        byteOffset=0,
        componentType=pygltflib.FLOAT,
        count=int(norm_arr.shape[0]),
        type=pygltflib.VEC3,
    ),
    pygltflib.Accessor(
        bufferView=uv_bv_idx,
        byteOffset=0,
        componentType=pygltflib.FLOAT,
        count=int(uv_arr.shape[0]),
        type=pygltflib.VEC2,
    ),
]

gltf.bufferViews = new_buffer_views
gltf.accessors = new_accessors
prim = gltf.meshes[0].primitives[0]
prim.indices = 0
prim.attributes = pygltflib.Attributes(POSITION=1, NORMAL=2, TEXCOORD_0=3)

full_blob = b''.join(blob_parts)
gltf.buffers = [pygltflib.Buffer(byteLength=len(full_blob))]
gltf.set_binary_blob(full_blob)

out_path = 'assets/amrita.glb'
gltf.save_binary(out_path)
print('Saved', out_path, 'size:', round(os.path.getsize(out_path) / 1e6, 2), 'MB')
