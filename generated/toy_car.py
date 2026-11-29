import FreeCAD as App
from FreeCAD import Vector, Placement, Rotation

BODY_LENGTH = 100.0
BODY_WIDTH = 50.0
BODY_HEIGHT = 30.0
WHEEL_RADIUS = 12.0
WHEEL_WIDTH = 8.0
WHEEL_GAP = 1.0
AXLE_INSET = 20.0
GROUND_CLEARANCE = 8.0

doc = App.newDocument("ToyCar")

body = doc.addObject("Part::Box", "Body")
body.Length = BODY_LENGTH
body.Width = BODY_WIDTH
body.Height = BODY_HEIGHT
body.Placement = Placement(Vector(0, 0, GROUND_CLEARANCE), Rotation())

left_y = -WHEEL_GAP - WHEEL_WIDTH
right_y = BODY_WIDTH + WHEEL_GAP
wheel_positions = {
    "Wheel_Front_Left": (BODY_LENGTH - AXLE_INSET, left_y),
    "Wheel_Front_Right": (BODY_LENGTH - AXLE_INSET, right_y),
    "Wheel_Rear_Left": (AXLE_INSET, left_y),
    "Wheel_Rear_Right": (AXLE_INSET, right_y),
}

wheels = []
for name, (x, y) in wheel_positions.items():
    wheel = doc.addObject("Part::Cylinder", name)
    wheel.Radius = WHEEL_RADIUS
    wheel.Height = WHEEL_WIDTH
    wheel.Placement = Placement(Vector(x, y, WHEEL_RADIUS), Rotation(Vector(1, 0, 0), -90))
    wheels.append(wheel)

doc.recompute()

if App.GuiUp:
    import FreeCADGui as Gui
    body.ViewObject.ShapeColor = (0.85, 0.15, 0.1)
    for wheel in wheels:
        wheel.ViewObject.ShapeColor = (0.15, 0.15, 0.15)
    for obj in [body] + wheels:
        obj.ViewObject.Visibility = True
    view = Gui.getDocument(doc.Name).activeView()
    view.viewAxometric()
    view.fitAll()
