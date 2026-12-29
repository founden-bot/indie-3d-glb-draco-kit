bl_info = {
    "name": "Almighty 3D Bridge (GLB/STL Audit & Export)",
    "author": "Almighty 3D (almighty.you)",
    "version": (1, 0, 0),
    "blender": (4, 0, 0),
    "location": "View3D > Sidebar (N) > Almighty 3D",
    "description": "Audit mesh triangle budgets, non-manifold print edges, and bone counts, then export clean GLB/STL or open zero-upload browser 3D tools.",
    "category": "Import-Export",
    "doc_url": "https://almighty.you/blend-to-glb",
    "tracker_url": "https://github.com/founden-bot/indie-3d-glb-draco-kit/issues",
}

import os
import webbrowser
import bpy
import bmesh


def _audit_selected(context):
    objs = [o for o in context.selected_objects if o.type in {"MESH", "ARMATURE"}]
    if not objs and context.active_object:
        objs = [context.active_object]

    tris = 0
    non_manifold = 0
    loose_verts = 0
    uv_layers = 0
    bones = 0
    unapplied_scale = False

    depsgraph = context.evaluated_depsgraph_get()
    for obj in objs:
        if any(abs(s - 1.0) > 1e-3 for s in obj.scale):
            unapplied_scale = True
        if obj.type == "ARMATURE" and obj.data:
            bones += len(obj.data.bones)
        elif obj.type == "MESH" and obj.data:
            uv_layers = max(uv_layers, len(obj.data.uv_layers))
            eval_obj = obj.evaluated_get(depsgraph)
            mesh = eval_obj.to_mesh()
            try:
                bm = bmesh.new()
                bm.from_mesh(mesh)
                bm.edges.ensure_lookup_table()
                bm.verts.ensure_lookup_table()
                for f in bm.faces:
                    tris += max(1, len(f.verts) - 2)
                for e in bm.edges:
                    if not e.is_manifold:
                        non_manifold += 1
                for v in bm.verts:
                    if not v.link_edges:
                        loose_verts += 1
                bm.free()
            finally:
                eval_obj.to_mesh_clear()

    return {
        "objects": len(objs),
        "tris": tris,
        "non_manifold": non_manifold,
        "loose_verts": loose_verts,
        "uv_layers": uv_layers,
        "bones": bones,
        "unapplied_scale": unapplied_scale,
    }


class ALMIGHTY_OT_audit_mesh(bpy.types.Operator):
    bl_idname = "almighty.audit_mesh"
    bl_label = "Run 3D Readiness Audit"
    bl_description = "Count triangles, non-manifold edges (3D printing), loose vertices, UVs, and armature bones"

    def execute(self, context):
        res = _audit_selected(context)
        sc = context.scene
        sc.almighty_audit_summary = (
            f"Tris: {res['tris']:,} | Non-manifold: {res['non_manifold']} | "
            f"Loose verts: {res['loose_verts']} | UVs: {res['uv_layers']} | Bones: {res['bones']}"
        )
        sc.almighty_audit_scale_warn = res["unapplied_scale"]
        sc.almighty_audit_print_ok = (res["non_manifold"] == 0 and res["tris"] > 0)
        sc.almighty_audit_vrchat_ok = (res["tris"] <= 70000 and res["tris"] > 0)
        self.report({"INFO"}, sc.almighty_audit_summary)
        return {"FINISHED"}


class ALMIGHTY_OT_export_glb(bpy.types.Operator):
    bl_idname = "almighty.export_glb"
    bl_label = "Export Clean Game/Web GLB"
    bl_description = "Apply scale if needed and export selected objects as binary GLB with textures packed"

    def execute(self, context):
        if not context.selected_objects:
            self.report({"WARNING"}, "Select at least one mesh or armature first.")
            return {"CANCELLED"}
        base_dir = bpy.path.abspath("//") or os.path.expanduser("~")
        name = bpy.path.clean_name(context.active_object.name if context.active_object else "almighty_export")
        filepath = os.path.join(base_dir, f"{name}.glb")
        bpy.ops.export_scene.gltf(
            filepath=filepath,
            export_format="GLB",
            use_selection=True,
            export_apply=True,
            export_texcoords=True,
            export_normals=True,
            export_materials="EXPORT",
            export_animations=True,
        )
        self.report({"INFO"}, f"Exported clean GLB: {filepath}")
        return {"FINISHED"}


class ALMIGHTY_OT_export_stl(bpy.types.Operator):
    bl_idname = "almighty.export_stl"
    bl_label = "Export 3D-Print STL"
    bl_description = "Export selected meshes with applied modifiers and scale as binary STL"

    def execute(self, context):
        if not context.selected_objects:
            self.report({"WARNING"}, "Select at least one mesh first.")
            return {"CANCELLED"}
        base_dir = bpy.path.abspath("//") or os.path.expanduser("~")
        name = bpy.path.clean_name(context.active_object.name if context.active_object else "almighty_print")
        filepath = os.path.join(base_dir, f"{name}.stl")
        if hasattr(bpy.ops.wm, "stl_export"):
            bpy.ops.wm.stl_export(filepath=filepath, export_selected_objects=True, apply_modifiers=True)
        else:
            bpy.ops.export_mesh.stl(filepath=filepath, use_selection=True, use_mesh_modifiers=True)
        self.report({"INFO"}, f"Exported binary STL: {filepath}")
        return {"FINISHED"}


class ALMIGHTY_OT_open_url(bpy.types.Operator):
    bl_idname = "almighty.open_url"
    bl_label = "Open in Almighty Browser Tool"
    url: bpy.props.StringProperty(default="https://almighty.you/glb-compressor")

    def execute(self, context):
        webbrowser.open(self.url)
        return {"FINISHED"}


class ALMIGHTY_PT_sidebar(bpy.types.Panel):
    bl_label = "Almighty 3D Bridge"
    bl_idname = "ALMIGHTY_PT_sidebar"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Almighty 3D"

    def draw(self, context):
        layout = self.layout
        sc = context.scene

        box = layout.box()
        box.label(text="1. Mesh & Rig Readiness", icon="CHECKMARK")
        box.operator("almighty.audit_mesh", icon="VIEWZOOM")
        if sc.almighty_audit_summary:
            box.label(text=sc.almighty_audit_summary)
            if sc.almighty_audit_scale_warn:
                box.label(text="Tip: Apply Scale (Ctrl+A) before export", icon="ERROR")
            box.label(
                text="3D Print: Watertight OK" if sc.almighty_audit_print_ok else "3D Print: Has open/non-manifold edges",
                icon="INFO",
            )
            box.label(
                text="VRChat/Game: Under 70k tris" if sc.almighty_audit_vrchat_ok else "VRChat/Game: Consider decimate/Draco",
                icon="INFO",
            )

        exp = layout.box()
        exp.label(text="2. Clean One-Click Export", icon="EXPORT")
        exp.operator("almighty.export_glb", icon="MESH_DATA")
        exp.operator("almighty.export_stl", icon="MOD_SOLIDIFY")

        tools = layout.box()
        tools.label(text="3. Zero-Upload Browser Tools", icon="WORLD")
        op = tools.operator("almighty.open_url", text="GLB Draco Compressor")
        op.url = "https://almighty.you/glb-compressor?utm_source=blender_addon"
        op = tools.operator("almighty.open_url", text="STL Watertight Repair")
        op.url = "https://almighty.you/stl-repair?utm_source=blender_addon"
        op = tools.operator("almighty.open_url", text="VRM 0.x / 1.0 Converter")
        op.url = "https://almighty.you/vrm-version-converter?utm_source=blender_addon"
        op = tools.operator("almighty.open_url", text="Make Rigged Avatar ($5 · See First)")
        op.url = "https://almighty.you/image-to-vrm?utm_source=blender_addon"
        op = tools.operator("almighty.open_url", text="Studio 3D Packs & Plans")
        op.url = "https://almighty.you/pricing?utm_source=blender_addon"


CLASSES = (
    ALMIGHTY_OT_audit_mesh,
    ALMIGHTY_OT_export_glb,
    ALMIGHTY_OT_export_stl,
    ALMIGHTY_OT_open_url,
    ALMIGHTY_PT_sidebar,
)


def register():
    for cls in CLASSES:
        bpy.utils.register_class(cls)
    bpy.types.Scene.almighty_audit_summary = bpy.props.StringProperty(default="")
    bpy.types.Scene.almighty_audit_scale_warn = bpy.props.BoolProperty(default=False)
    bpy.types.Scene.almighty_audit_print_ok = bpy.props.BoolProperty(default=False)
    bpy.types.Scene.almighty_audit_vrchat_ok = bpy.props.BoolProperty(default=False)


def unregister():
    for cls in reversed(CLASSES):
        bpy.utils.unregister_class(cls)
    del bpy.types.Scene.almighty_audit_summary
    del bpy.types.Scene.almighty_audit_scale_warn
    del bpy.types.Scene.almighty_audit_print_ok
    del bpy.types.Scene.almighty_audit_vrchat_ok


if __name__ == "__main__":
    register()
