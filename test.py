from mesh_gen import cube, sphere, plane
c = cube()
assert c.vertex_count() == 8
assert c.face_count() == 6
s = sphere(1, 8, 16)
assert s.vertex_count() > 10
assert s.face_count() > 10
p = plane(1, 1, 2)
assert p.vertex_count() == 9
obj = c.to_obj()
assert "v " in obj and "f " in obj
print("Mesh gen tests passed")