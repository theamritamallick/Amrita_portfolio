import subprocess, struct, json

with open('scratch/amrita_orig.glb', 'wb') as f:
    subprocess.run(['git', 'show', '393db84:assets/amrita.glb'], stdout=f, check=True)

def inspect_glb(path):
    with open(path, 'rb') as f:
        magic, version, length = struct.unpack('<III', f.read(12))
        chunk_len, chunk_type = struct.unpack('<II', f.read(8))
        gltf = json.loads(f.read(chunk_len).decode('utf-8'))
    print(path, 'size:', round(length / 1e6, 2), 'MB')
    print('  meshes:', len(gltf.get('meshes', [])))
    for m in gltf.get('meshes', []):
        for p in m.get('primitives', []):
            idx = p.get('indices')
            acc = gltf['accessors'][idx] if idx is not None else None
            print('   prim attrs:', list(p.get('attributes', {}).keys()), 'tris:', (acc['count']//3 if acc else '?'))
    print('  images:', len(gltf.get('images', [])))
    for i, img in enumerate(gltf.get('images', [])):
        bv = gltf['bufferViews'][img['bufferView']]
        print(f'   img {i}:', img.get('mimeType'), round(bv['byteLength']/1e6, 2), 'MB')
    print('  extensionsUsed:', gltf.get('extensionsUsed'))

inspect_glb('scratch/amrita_orig.glb')
inspect_glb('assets/amrita.glb')
