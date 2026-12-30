import bpy
from mathutils import Vector

cowl = bpy.data.objects["Cowling"]
ladder = bpy.data.objects["BoardingLadder"]

# 1. Orange copy of the airframe material, added as a second slot on the cowling
base_mat = bpy.data.materials["Airframe white"]
orange = base_mat.copy()
orange.name = "Airframe orange"
bsdf = [n for n in orange.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]
bsdf.inputs["Base Color"].default_value = (1.0, 0.35, 0.0, 1.0)
orange.diffuse_color = (1.0, 0.35, 0.0, 1.0)
cowl.data.materials.append(orange)
orange_idx = len(cowl.data.materials) - 1

# 2. Geometry Nodes modifier after the Mirror: faces of the mirrored copy
#    (the fuel truck side, world x < 0) get the orange slot.
#    Cowling sits at local x offset 3.4; mirrored copies have local x < -6, originals > -1.
ng = bpy.data.node_groups.new("CowlingTruckSidePaint", "GeometryNodeTree")
ng.interface.new_socket(name="Geometry", in_out='INPUT', socket_type='NodeSocketGeometry')
ng.interface.new_socket(name="Geometry", in_out='OUTPUT', socket_type='NodeSocketGeometry')
gin = ng.nodes.new("NodeGroupInput")
gout = ng.nodes.new("NodeGroupOutput")
pos = ng.nodes.new("GeometryNodeInputPosition")
sep = ng.nodes.new("ShaderNodeSeparateXYZ")
cmp_ = ng.nodes.new("FunctionNodeCompare")
cmp_.data_type = 'FLOAT'
cmp_.operation = 'LESS_THAN'
cmp_.inputs[1].default_value = -3.4
setm = ng.nodes.new("GeometryNodeSetMaterialIndex")
setm.inputs["Material Index"].default_value = orange_idx
ng.links.new(pos.outputs["Position"], sep.inputs["Vector"])
ng.links.new(sep.outputs["X"], cmp_.inputs[0])
ng.links.new(cmp_.outputs["Result"], setm.inputs["Selection"])
ng.links.new(gin.outputs["Geometry"], setm.inputs["Geometry"])
ng.links.new(setm.outputs["Geometry"], gout.inputs["Geometry"])
mod = cowl.modifiers.new("TruckSidePaint", 'NODES')
mod.node_group = ng

# 3. Pull the boarding ladder 1.5 m straight out sideways (+X, away from the fuselage)
ladder.location.x += 1.5
print("ladder location now", tuple(ladder.location))
print("orange slot index", orange_idx, "slots", [s.material.name for s in cowl.material_slots])
