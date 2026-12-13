import numpy as np
import pygltflib

def check_uv_edges(path):
    gltf = pygltflib.GLTF2().load(path)
    blob = gltf.binary_blob()
    prim = gltf.meshes[0].primitives[0]

    def read_acc(idx):
        acc = gltf.accessors[idx]
        bv = gltf.bufferViews[acc.bufferView]
        off = (bv.byteOffset or 0) + (acc.byteOffset or 0)
        dt = {5123: np.uint16, 5125: np.uint32, 5126: np.float32}[acc.componentType]
        nc = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3}[acc.type]
        arr = np.frombuffer(blob, dtype=dt, count=acc.count * nc, offset=off)
        return arr.reshape(-1, nc) if nc > 1 else arr

    uv = read_acc(prim.attributes.TEXCOORD_0)
    idx = read_acc(prim.indices).reshape(-1, 3)

    e0 = np.linalg.norm(uv[idx[:, 1]] - uv[idx[:, 0]], axis=1)
    e1 = np.linalg.norm(uv[idx[:, 2]] - uv[idx[:, 1]], axis=1)
    e2 = np.linalg.norm(uv[idx[:, 0]] - uv[idx[:, 2]], axis=1)
    max_e = np.maximum(e0, np.maximum(e1, e2))

    print(path)
    print('  tris:', len(idx), 'verts:', len(uv))
    print('  max UV edge:', round(float(max_e.max()), 5),
          '99.9th pct:', round(float(np.percentile(max_e, 99.9)), 5),
          'median:', round(float(np.median(max_e)), 5))
    print('  tris with UV edge > 0.05:', int((max_e > 0.05).sum()))
    print('  tris with UV edge > 0.10:', int((max_e > 0.10).sum()))

check_uv_edges('scratch/amrita_orig.glb')
check_uv_edges('assets/amrita.glb')
