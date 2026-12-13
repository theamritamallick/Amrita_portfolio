import pymeshlab
import numpy as np

ms = pymeshlab.MeshSet()
ms.load_new_mesh('scratch/amrita_orig.glb')
m = ms.current_mesh()
print('Loaded mesh:', m.vertex_number(), 'verts,', m.face_number(), 'faces')
print('Has wedge texcoord:', m.has_wedge_tex_coord(), 'Has vertex texcoord:', m.has_vertex_tex_coord())

ms.meshing_decimation_quadric_edge_collapse_with_texture(
    targetfacenum=180000,
    preserveboundary=True,
    preservenormal=True,
    planarquadric=True,
    qualitythr=0.3
)
m2 = ms.current_mesh()
print('Decimated mesh:', m2.vertex_number(), 'verts,', m2.face_number(), 'faces')
print('Has wedge texcoord:', m2.has_wedge_tex_coord(), 'Has vertex texcoord:', m2.has_vertex_tex_coord())

ms.save_current_mesh('scratch/amrita_meshlab.glb')
import os
print('Saved scratch/amrita_meshlab.glb:', round(os.path.getsize('scratch/amrita_meshlab.glb') / 1e6, 2), 'MB')
