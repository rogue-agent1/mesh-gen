#!/usr/bin/env python3
"""3D mesh generator (OBJ format). Zero dependencies."""
import math, sys

class Mesh:
    def __init__(self):
        self.vertices = []
        self.faces = []
        self.normals = []

    def add_vertex(self, x, y, z):
        self.vertices.append((x, y, z))
        return len(self.vertices)

    def add_face(self, *indices):
        self.faces.append(indices)

    def to_obj(self):
        lines = []
        for v in self.vertices:
            lines.append(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}")
        for n in self.normals:
            lines.append(f"vn {n[0]:.6f} {n[1]:.6f} {n[2]:.6f}")
        for f in self.faces:
            indices = " ".join(str(i) for i in f)
            lines.append(f"f {indices}")
        return "\n".join(lines)

    def save(self, path):
        with open(path, "w") as f: f.write(self.to_obj())

    def vertex_count(self): return len(self.vertices)
    def face_count(self): return len(self.faces)

def cube(size=1):
    m = Mesh(); s = size/2
    verts = [(-s,-s,-s),(s,-s,-s),(s,s,-s),(-s,s,-s),(-s,-s,s),(s,-s,s),(s,s,s),(-s,s,s)]
    for v in verts: m.add_vertex(*v)
    faces = [(1,2,3,4),(5,8,7,6),(1,5,6,2),(2,6,7,3),(3,7,8,4),(4,8,5,1)]
    for f in faces: m.add_face(*f)
    return m

def sphere(radius=1, rings=16, segments=32):
    m = Mesh()
    m.add_vertex(0, radius, 0)
    for i in range(1, rings):
        phi = math.pi * i / rings
        for j in range(segments):
            theta = 2*math.pi * j / segments
            x = radius * math.sin(phi) * math.cos(theta)
            y = radius * math.cos(phi)
            z = radius * math.sin(phi) * math.sin(theta)
            m.add_vertex(x, y, z)
    m.add_vertex(0, -radius, 0)
    # Top cap
    for j in range(segments):
        m.add_face(1, j+2, (j+1)%segments+2)
    # Middle
    for i in range(rings-2):
        for j in range(segments):
            c = i*segments+2; n = (i+1)*segments+2
            j1 = j; j2 = (j+1)%segments
            m.add_face(c+j1, n+j1, n+j2, c+j2)
    # Bottom cap
    last = len(m.vertices)
    base = (rings-2)*segments+2
    for j in range(segments):
        m.add_face(last, base+(j+1)%segments, base+j)
    return m

def plane(width=1, height=1, subdivs=1):
    m = Mesh(); hw, hh = width/2, height/2
    for j in range(subdivs+1):
        for i in range(subdivs+1):
            x = -hw + width*i/subdivs
            z = -hh + height*j/subdivs
            m.add_vertex(x, 0, z)
    for j in range(subdivs):
        for i in range(subdivs):
            v = j*(subdivs+1)+i+1
            m.add_face(v, v+1, v+subdivs+2, v+subdivs+1)
    return m

if __name__ == "__main__":
    c = cube()
    c.save("cube.obj")
    print(f"Cube: {c.vertex_count()} verts, {c.face_count()} faces")
    s = sphere()
    s.save("sphere.obj")
    print(f"Sphere: {s.vertex_count()} verts, {s.face_count()} faces")
