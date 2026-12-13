import pymeshlab
import pygltflib
import numpy as np

ms = pymeshlab.MeshSet()
ms.load_new_mesh('scratch/amrita_orig.glb')
m = ms.current_mesh()
wt = m.wedge_tex_coord_matrix()
vm = m.vertex_matrix()
print('MeshLab verts:', vm.shape, 'faces:', m.face_matrix().shape, 'wedge_tc:', wt.shape)
print('MeshLab wedge_tc min/max:', wt.min(axis=0), wt.max(axis=0))
print('MeshLab first 3 wedge_tc:', wt[:3])

# Check original GLB TEXCOORD_0
gltf = pygltflib.GLTF2().load('scratch/amrita_orig.glb')
prim = gltf.meshes[0].primitives[0]
blob = gltf.binary_blob()

def read_accessor(gltf, blob, acc_idx):
    acc = gltf.accessors[acc_idx]
    bv = gltf.bufferViews[acc.bufferView]
    offset = (bv.byteOffset or 0) + (acc.byteOffset or 0)
    dtype_map = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
    comp_map = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
    dt = dtype_map[acc.componentType]
    nc = comp_map[acc.type]
    arr = np.frombuffer(blob, dtype=dt, count=acc.count * nc, offset=offset)
    return arr.reshape(-1, nc) if nc > 1 else arr

uv_orig = read_accessor(gltf, blob, prim.attributes.TEXCOORD_0)
pos_orig = read_accessor(gltf, blob, prim.attributes.POSITION)
idx_orig = read_accessor(gltf, blob, prim.indices)
print('GLB orig pos:', pos_orig.shape, 'uv:', uv_orig.shape, 'idx:', idx_orig.shape)
print('GLB orig uv min/max:', uv_orig.min(axis=0), uv_orig.max(axis=0))
print('GLB orig first 3 face UVs:', uv_orig[idx_orig[:3]])
