"""Blender: set up a stereogram camera keyed to the animation timeline.

Run inside Blender (Scripting workspace > Open > Run Script), or:
    blender scene.blend --python tools/blender_stereogram_camera.py

TRACK mode (flat stereograms, options B and C in docs/animated-holograms.md):
    A camera slides along X from -TRACK_LENGTH/2 to +TRACK_LENGTH/2 over frames 1..FRAMES,
    always pointing straight ahead (-Y), with lens shift so the zero-parallax plane stays
    centred. Parallel cameras with shift, not toe-in, avoid keystone distortion.

ORBIT mode (cylindrical multiplex, option D):
    A camera on a pivot turns once around the origin over the frame range.

Match the printer: TRACK_LENGTH / DISTANCE = slit travel / LCD-to-H1 distance.
The scene's own animation should use the same frame range, so frame i is both
moment i and viewpoint i.
"""

import math

import bpy

MODE = "TRACK"          # "TRACK" or "ORBIT"
FRAMES = 120            # number of exposures (slit positions)
DISTANCE = 3.0          # metres from camera line to the zero-parallax plane (through the origin)
TRACK_LENGTH = 2.4      # metres; 2.4 / 3.0 matches a 240 mm slit run at 300 mm
FOCAL_MM = 50.0
SENSOR_MM = 36.0
HEIGHT = 0.0            # camera height (Z)
NAME = "StereogramCam"


def make_camera(scene):
    data = bpy.data.cameras.new(NAME)
    data.lens = FOCAL_MM
    data.sensor_width = SENSOR_MM
    data.sensor_fit = "HORIZONTAL"
    data.dof.use_dof = False
    cam = bpy.data.objects.new(NAME, data)
    scene.collection.objects.link(cam)
    scene.camera = cam
    return cam


def setup_track(scene, cam):
    # Camera at y = -DISTANCE looking toward +Y (rotation X = 90 deg).
    cam.rotation_euler = (math.radians(90.0), 0.0, 0.0)
    plane_width = DISTANCE * SENSOR_MM / FOCAL_MM
    for i in range(FRAMES):
        frame = scene.frame_start + i
        t = i / (FRAMES - 1) if FRAMES > 1 else 0.5
        x = (t - 0.5) * TRACK_LENGTH
        cam.location = (x, -DISTANCE, HEIGHT)
        # Shift the frame back toward the origin so the zero-parallax plane stays centred.
        cam.data.shift_x = -x / plane_width
        cam.keyframe_insert("location", frame=frame)
        cam.data.keyframe_insert("shift_x", frame=frame)


def setup_orbit(scene, cam):
    pivot = bpy.data.objects.new(NAME + "_Pivot", None)
    scene.collection.objects.link(pivot)
    cam.parent = pivot
    cam.location = (0.0, -DISTANCE, HEIGHT)
    cam.rotation_euler = (math.radians(90.0), 0.0, 0.0)
    start = scene.frame_start
    end = start + FRAMES  # one step past the last frame, so frame 1 and the final frame don't repeat a view
    pivot.rotation_euler = (0.0, 0.0, 0.0)
    pivot.keyframe_insert("rotation_euler", index=2, frame=start)
    pivot.rotation_euler = (0.0, 0.0, math.radians(360.0))
    pivot.keyframe_insert("rotation_euler", index=2, frame=end)



def main():
    scene = bpy.context.scene
    scene.frame_end = scene.frame_start + FRAMES - 1
    cam = make_camera(scene)
    # New keys get linear interpolation (constant camera speed); the user's preference is restored after.
    edit = bpy.context.preferences.edit
    previous = edit.keyframe_new_interpolation_type
    edit.keyframe_new_interpolation_type = "LINEAR"
    try:
        if MODE == "ORBIT":
            setup_orbit(scene, cam)
        else:
            setup_track(scene, cam)
    finally:
        edit.keyframe_new_interpolation_type = previous
    print(f"{NAME}: {MODE}, {FRAMES} frames ({scene.frame_start}-{scene.frame_end})")


main()
