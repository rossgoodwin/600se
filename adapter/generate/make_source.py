import os
P='./project/';os.makedirs(P,exist_ok=True)
w=lambda n,t:open(P+n,'w').write(t)
w('body.part.txt','''partdown 3
part "Body" {
  material "6061-T6"
  color "#2c2c2f"
  made by machine then coat
  or made by print(process: "SLS"), material "PA12"
  or made by print, material "PETG"

  // rough: from video. This is the one depth that changes focus, so check it with a caliper first.
  param seat_depth = 6.1 mm in 4..9 mm "Camera seat to film-back seat"
  param length = 119.4 mm in 117..122 mm "Body length"
  param width = 114.4 mm in 112..117 mm "Body width"
  param open_l = 82.3 mm in 80..85 mm "Opening length"
  param open_w = 58.3 mm in 56..61 mm "Opening width"
  param channel = 80.8 mm in 79..83 mm "Film-back channel width"
  param recess = 51.3 mm in 50..53 mm "Camera recess, half width"
  // rough: heights from video, good to about 1 mm.
  param floor_depth = 3.1 mm in 2..4.5 mm "Camera recess depth"
  param ledge_h = 4.2 mm in 3..6 mm "Ledge above film-back seat"
  param bar_h = 6.9 mm in 5..8.5 mm "Side bars above seat"
  param rail_h = 5.2 mm in 4..6.5 mm "End rail above seat"
  param rail_t = 1 mm in 0.5..2 mm "Mount rail thickness"
  param ear_x = 63.2 mm in 61..65 mm "Ear reach from center"

  let cam = -seat_depth
  let ledge_y = channel / 2
  let bar_y = 43.9 mm
  let well_z = cam + 3.4 mm

  // The plate that joins camera and film back, with both ears.
  sketch plate_plan on xy(cam) {
    slab = rect(length, width, corner: 5 mm)
    ears = polygon([[-ear_x, -16 mm], [-length / 2 + 1 mm, -19 mm], [length / 2 - 1 mm, -19 mm], [ear_x, -16 mm], [ear_x, 16 mm], [length / 2 - 1 mm, 19 mm], [-length / 2 + 1 mm, 19 mm], [-ear_x, 16 mm]], corner: 1.5 mm)
    outline = slab + ears
  }
  plate = extrude(plate_plan, seat_depth)

  // Two side bars that carry the locking plates.
  sketch bar_plan on xy(-1 mm) {
    slab = rect(length, width, corner: 5 mm)
    outline = slab - rect(length + 10 mm, 2 * bar_y)
  }
  bars = extrude(bar_plan, bar_h + 1 mm)
  bar_round = fillet(edges(bars.top, bars.sides, convex), 1.8 mm)

  // Lower ledge that guides the edge of the film back.
  sketch ledge_plan on xy(-1 mm) {
    north = rect(length, bar_y - ledge_y + 1 mm, center: [0, (bar_y + ledge_y + 1 mm) / 2])
    south = rect(length, bar_y - ledge_y + 1 mm, center: [0, -(bar_y + ledge_y + 1 mm) / 2])
  }
  ledges = extrude(ledge_plan, ledge_h + 1 mm)

  // Holes for the four strap screws.
  sketch screw_plan on xy(bar_h) {
    holes = repeat(circle(d: 2.9 mm), at: [[-29.3 mm, 46.7 mm], [32.1 mm, 46.7 mm], [-29.3 mm, -46.7 mm], [32.1 mm, -46.7 mm]])
  }
  strap_screw_holes = cut(screw_plan, depth: 4 mm)

  // Small gap near the right end of each ledge.
  sketch gap_plan on xy(ledge_h) {
    gap_n = rect(1 mm, 3.4 mm, center: [50.5 mm, 42.1 mm])
    gap_s = rect(1 mm, 3.4 mm, center: [50.5 mm, -42.1 mm])
  }
  ledge_gaps = cut(gap_plan, depth: 2 mm)

  // Pocket in each ledge for the spring catch.
  sketch catch_plan on xy(ledge_h) {
    catch_n = rect(25 mm, 3.6 mm, center: [-12 mm, 42.1 mm])
    catch_s = rect(25 mm, 3.6 mm, center: [-12 mm, -42.1 mm])
  }
  catch_pockets = cut(catch_plan, depth: 0.8 mm)

  // Raised end rail that stops the film back.
  sketch end_plan on xy(-1 mm) { rail = rect(3.4 mm, 2 * ledge_y - 2 mm, center: [-length / 2 + 1.7 mm, 0]) }
  end_rail = extrude(end_plan, rail_h + 1 mm)
  end_rail_screws = hole(end_rail.top, at: [[-58 mm, 35.7 mm], [-58 mm, -0.2 mm], [-58 mm, -35 mm]], d: 1.7 mm, depth: 4 mm, countersink_d: 2.5 mm)

  // Recess on the camera side, in two steps.
  sketch step_plan on xy(cam) { step = rect(100 mm, 99.8 mm, corner: 0.6 mm) }
  cam_step = cut(step_plan, depth: floor_depth, both: true)
  sketch floor_plan on xy(cam) { floor = rect(95.3 mm, 94.8 mm, corner: 0.6 mm) }
  cam_floor = cut(floor_plan, depth: 2 * floor_depth, both: true)
  // Shallow line around the recess.
  sketch line_plan on xy(cam) { ring = rect(2 * recess, 2 * recess, corner: 1.5 mm) - rect(2 * recess - 0.5 mm, 2 * recess - 0.5 mm, corner: 1.3 mm) }
  rim_line = cut(line_plan, depth: 0.6 mm, both: true)

  // The opening that light passes through.
  sketch open_plan on xy { opening = rect(open_l, open_w, corner: 0.5 mm) }
  opening = cut(open_plan)
  // Three fine steps around it, which cut reflections.
  sketch baffle_a_plan on xy(cam) { a = rect(open_l + 1.8 mm, open_w + 1.1 mm, corner: 0.4 mm) }
  baffle_a = cut(baffle_a_plan, depth: 2 * (seat_depth - 0.6 mm), both: true)
  sketch baffle_b_plan on xy(cam) { b = rect(open_l + 3.6 mm, open_w + 2.2 mm, corner: 0.4 mm) }
  baffle_b = cut(baffle_b_plan, depth: 2 * (seat_depth - 1.4 mm), both: true)
  sketch baffle_c_plan on xy(cam) { c = rect(open_l + 5.4 mm, open_w + 3.3 mm, corner: 0.4 mm) }
  baffle_c = cut(baffle_c_plan, depth: 2 * (seat_depth - 2.2 mm), both: true)

  // Light-trap grooves on the film-back seat.
  sketch groove_plan on xy {
    e1 = rect(1.2 mm, 72 mm, center: [48.9 mm, -0.7 mm], corner: 0.5 mm)
    e2 = rect(1.2 mm, 72 mm, center: [50.9 mm, -0.7 mm], corner: 0.5 mm)
    e3 = rect(1.2 mm, 72 mm, center: [52.9 mm, -0.7 mm], corner: 0.5 mm)
    wide = rect(1.7 mm, 77.5 mm, center: [45.3 mm, 0])
    w1 = rect(1.1 mm, 59 mm, center: [-45.3 mm, 0], corner: 0.4 mm)
    w2 = rect(1.1 mm, 59 mm, center: [-43.3 mm, 0], corner: 0.4 mm)
  }
  light_grooves = cut(groove_plan, depth: 0.5 mm)
  // Deeper slots beside the opening and the end rail.
  sketch slot_plan on xy {
    east = rect(1.75 mm, 77.5 mm, center: [43.575 mm, 0])
    west = rect(1.2 mm, 78 mm, center: [-55.75 mm, 0])
  }
  deep_slots = cut(slot_plan, depth: 1 mm)
  // Shallow beds for the felt.
  sketch felt_plan on xy {
    north = rect(86 mm, 8 mm, center: [-3.4 mm, 34.6 mm])
    south = rect(86 mm, 8 mm, center: [-3.4 mm, -34.6 mm])
    west = rect(2.3 mm, 78 mm, center: [-54 mm, 0])
  }
  felt_beds = cut(felt_plan, depth: 0.5 mm)

  // Notches along the open end.
  sketch notch_plan on xy {
    notch_n = rect(3 mm, 16.5 mm, center: [59.7 mm, 26.8 mm])
    notch_s = rect(3 mm, 16.5 mm, center: [59.7 mm, -27.8 mm])
  }
  end_notches = cut(notch_plan, depth: 1.2 mm)
  ear_screws = hole(plate.top.near([57 mm, 0, 0]), at: [[59.2 mm, 13.7 mm], [59.2 mm, -14.4 mm]], d: 2.5 mm, depth: 3 mm, countersink_d: 5.2 mm)

  // Beds for the four bare-metal mount rails.
  sketch rail_plan on xy(cam) {
    beds = repeat(rect(7.95 mm, 39.3 mm), at: [[56.7 mm, 38.5 mm], [56.7 mm, -38.5 mm], [-56.7 mm, 38.5 mm], [-56.7 mm, -38.5 mm]])
  }
  rail_beds = cut(rail_plan, depth: 2 * rail_t, both: true)

  // Button pockets in the two ears.
  sketch pocket_plan on xy(cam) {
    pocket_e = slot(from: [59.2 mm, -13.6 mm], to: [59.2 mm, 13.6 mm], width: 6.6 mm)
    pocket_w = slot(from: [-59.2 mm, -13.6 mm], to: [-59.2 mm, 13.6 mm], width: 6.6 mm)
  }
  pockets = cut(pocket_plan, depth: 1.6 mm, both: true)
  // rough: how deep the button wells go is a guess.
  sketch well_plan on xy(cam) {
    wells = repeat(rect(5.4 mm, 11 mm, corner: 0.6 mm), at: [[59.3 mm, 7.3 mm], [59.3 mm, -7.3 mm], [-59.3 mm, 7.3 mm], [-59.3 mm, -7.3 mm]])
  }
  wells = cut(well_plan, depth: 6.8 mm, both: true)

  // Round molding marks and the small holes of the catch screws.
  sketch mark_plan on xy(cam + floor_depth) {
    marks = repeat(circle(d: 5.8 mm) - circle(d: 5.4 mm), at: [[33.5 mm, 37.1 mm], [33.5 mm, -37.1 mm], [-33.5 mm, 37.1 mm], [-33.5 mm, -37.1 mm], [44.1 mm, 43.9 mm], [44.1 mm, -43.9 mm], [-44.1 mm, 43.9 mm], [-44.1 mm, -43.9 mm]])
  }
  mold_marks = cut(mark_plan, depth: 0.3 mm, both: true)
  sketch pit_plan on xy(cam + floor_depth) {
    pits = repeat(circle(d: 1.6 mm), at: [[-15.9 mm, 41.6 mm], [-21.9 mm, 41.6 mm], [-15.9 mm, -41.6 mm], [-21.9 mm, -41.6 mm]])
  }
  catch_screw_holes = cut(pit_plan, depth: 13 mm, both: true)

  frame origin = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame rails_a = place(origin: [56.2 mm, 38.05 mm, cam], z: [0, 0, -1], x: [1, 0, 0])
  frame rails_b = place(origin: [-56.2 mm, -38.05 mm, cam], z: [0, 0, -1], x: [-1, 0, 0])
  frame rails_c = place(origin: [56.2 mm, -38.05 mm, cam], z: [0, 0, -1], x: [1, 0, 0])
  frame rails_d = place(origin: [-56.2 mm, 38.05 mm, cam], z: [0, 0, -1], x: [-1, 0, 0])
  frame button_a = place(origin: [59.3 mm, 6.8 mm, well_z], z: [0, 0, -1], x: [1, 0, 0])
  frame button_b = place(origin: [59.3 mm, -6.8 mm, well_z], z: [0, 0, -1], x: [1, 0, 0])
  frame button_c = place(origin: [-59.3 mm, 6.8 mm, well_z], z: [0, 0, -1], x: [1, 0, 0])
  frame button_d = place(origin: [-59.3 mm, -6.8 mm, well_z], z: [0, 0, -1], x: [1, 0, 0])
  // The plates slide 12.5 along the bar, and their slanted slots draw the teeth in by 3.4.
  frame slide_n = place(origin: [0, 0, bar_h], z: [12.5, -3.4, 0], x: [0, 0, 1])
  frame slide_s = place(origin: [0, 0, bar_h], z: [12.5, 3.4, 0], x: [0, 0, 1])
  frame bed = place(origin: [0, 0, bar_h], z: [0, 0, 1], x: [1, 0, 0])
  frame catch_n = place(origin: [0, 0, ledge_h - 0.8 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame end_screws = axis(end_rail_screws, at: end_rail.top)
  frame ear_seats = axis(ear_screws, at: plate.top.near([57 mm, 0, 0]))
  frame felt_n = place(origin: [-3.4 mm, 34.6 mm, -0.5 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame felt_s = place(origin: [-3.4 mm, -34.6 mm, -0.5 mm], z: [0, 0, 1], x: [1, 0, 0])
  frame felt_w = place(origin: [-54 mm, 0, -0.5 mm], z: [0, 0, 1], x: [0, 1, 0])
}
''')
w('lock_plate.part.txt','''partdown 3
part "Locking plate" {
  material "304 stainless"
  color "#c9c7c0"
  made by laser then bend
  or made by stamp then bend

  param thick = 0.9 mm in 0.6..1.5 mm "Thickness"
  // rough: video shows the hooks reach 5 to 7 above the seat side of the plate.
  param hook_h = 5.5 mm in 3..7 mm "Hook height"

  // Drawn in the open position, for the upper bar. The two teeth hold the film back.
  sketch plan on xy {
    blank = polygon([[-58.8 mm, 49 mm], [-56 mm, 49 mm], [-49 mm, 41.2 mm], [-28.5 mm, 41.2 mm], [-22.5 mm, 47.3 mm], [11 mm, 47.3 mm], [17.2 mm, 41.2 mm], [37.5 mm, 41.2 mm], [43.5 mm, 47.4 mm], [44 mm, 47.9 mm], [45.3 mm, 47.9 mm], [45.3 mm, 54.8 mm], [-58.8 mm, 54.8 mm]])
    // The strap hides most of each slot. Both ends that show in the video agree with this slant.
    slot_w = slot(from: [-29.3 mm, 46.7 mm], to: [-41.8 mm, 50.1 mm], width: 3.3 mm)
    slot_e = slot(from: [32.1 mm, 46.7 mm], to: [19.6 mm, 50.1 mm], width: 3.3 mm)
    outline = blank - slot_w - slot_e
  }
  sheet = extrude(plan, thick)
  // Finger hooks at both ends.
  sketch hook_plan on xy {
    hook_w = rect(1 mm, 6 mm, center: [-58.3 mm, 52 mm])
    hook_e = rect(1 mm, 7.1 mm, center: [44.8 mm, 51.45 mm])
  }
  hooks = extrude(hook_plan, hook_h)
  hook_round = fillet(edges(hooks.end, hooks.sides, convex), 0.4 mm)
  frame seat = place(origin: [0, 0, 0], z: [12.5, -3.4, 0], x: [0, 0, 1])
}
''')
w('strap.part.txt','''partdown 3
part "Hold-down strap" {
  material "1095 spring steel" (density: 7850 kg/m3)
  color "#26262a"
  made by laser then bend then coat
  param strap_w = 7.6 mm in 6.5..9 mm "Width"
  // Runs over the locking plate, and its bent ends press on it.
  sketch side on xz {
    bow = polygon([[-41.5 mm, 0.92 mm], [-39.9 mm, 0.92 mm], [-38.6 mm, 1.4 mm], [39.2 mm, 1.4 mm], [40.5 mm, 0.92 mm], [42.6 mm, 0.92 mm], [42.6 mm, 1.7 mm], [41 mm, 1.7 mm], [39.6 mm, 2.2 mm], [-39 mm, 2.2 mm], [-40.4 mm, 1.7 mm], [-41.5 mm, 1.7 mm]])
  }
  strap = extrude(side, strap_w, from: -51 mm)
  screw_holes = hole(strap.top, at: [[-29.3 mm, 46.7 mm], [32.1 mm, 46.7 mm]], d: 3 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
  frame screws = axis(screw_holes, at: strap.top)
}
''')
w('strap_screw.part.txt','''partdown 3
part "Strap screw" {
  material "360 brass"
  color "#cfcbbf"
  bought
  designation "Shoulder screw, slotted, 5.2 mm head"
  sketch head_plan on xy { head = circle(d: 5.2 mm) }
  head = extrude(head_plan, 2.1 mm)
  rim = fillet(edges(head.top, head.sides), 0.4 mm)
  sketch cut_plan on head.top { slit = rect(6 mm, 0.7 mm, turn: 70 deg) }
  slit = cut(cut_plan, depth: 0.7 mm)
  sketch shank_plan on xy { shank = circle(d: 2.9 mm) }
  shank = extrude(shank_plan, 6 mm, down: true)
  frame under = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('mount_rail.part.txt','''partdown 3
part "Mount rail" {
  material "304 stainless"
  color "#b9b7b2"
  made by machine
  or made by laser
  param thick = 1 mm in 0.5..2 mm "Thickness"
  param rail_w = 6.9 mm in 6..8 mm "Width"
  param rail_l = 38.3 mm in 36..40 mm "Length"
  // Bare metal that the camera's latch slides on. One corner follows the body.
  sketch plan on xy { outline = rect(rail_w, rail_l, corner: [0.3 mm, 5 mm, 0.3 mm, 0.3 mm]) }
  rail = extrude(plan, thick, down: true)
  frame face = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('button.part.txt','''partdown 3
part "Button" {
  material "ABS"
  color "#3a3a3e"
  made by injection_mold
  or made by print, material "PETG"
  // rough: height from video.
  param proud = 4.2 mm in 2.5..5.5 mm "Height above the mount rails"
  sketch plan on xy { outline = rect(4.3 mm, 9.2 mm, corner: 0.8 mm) }
  key = extrude(plan, 3.4 mm + proud)
  soft = fillet(edges(key.top, key.sides), 0.6 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('catch.part.txt','''partdown 3
part "Spring catch" {
  material "1095 spring steel" (density: 7850 kg/m3)
  color "#3b3a3a"
  made by laser then bend
  // rough: only its top shows in the video.
  sketch base_plan on xy { leaf = rect(22 mm, 3 mm, center: [-13 mm, 42.1 mm]) }
  leaf = extrude(base_plan, 0.7 mm)
  sketch curl_plan on xz { curl = circle(d: 4 mm, center: [-4 mm, 2 mm]) - circle(d: 2.8 mm, center: [-4 mm, 2 mm]) - rect(3 mm, 3 mm, center: [-6 mm, 1.4 mm]) }
  curl = extrude(curl_plan, 3 mm, from: -43.6 mm)
  leaf_screws = hole(leaf.top, at: [[-15.9 mm, 41.6 mm], [-21.9 mm, 41.6 mm]], d: 1.6 mm, countersink_d: 2.6 mm)
  frame screws = axis(leaf_screws, at: leaf.top)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('felt_strip.part.txt','''partdown 3
part "Light seal felt" {
  material "Felt" (density: 250 kg/m3)
  color "#3a3836"
  made by cut
  param length = 86 mm in 50..100 mm "Length"
  param strip_w = 8 mm in 2..10 mm "Width"
  sketch plan on xy { outline = rect(length, strip_w) }
  felt = extrude(plan, 0.5 mm)
  frame base = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('main.asm.txt','''partdown 3
assembly "Polaroid 600 SE G adapter" {
  // Top is the film-back side, with z = 0 on its seat. Bottom faces the camera.
  use body = part("body.part")
  use felt_n = part("felt_strip.part")
  use felt_s = part("felt_strip.part")
  use felt_w = part("felt_strip.part", length: 78 mm, strip_w: 2.3 mm)
  use rail_a = part("mount_rail.part")
  use rail_b = part("mount_rail.part")
  use rail_c = part("mount_rail.part", mirror: xz)
  use rail_d = part("mount_rail.part", mirror: xz)
  use button_a = part("button.part")
  use button_b = part("button.part")
  use button_c = part("button.part")
  use button_d = part("button.part")
  use plate_n = part("lock_plate.part")
  use plate_s = part("lock_plate.part", mirror: xz)
  use strap_n = part("strap.part")
  use strap_s = part("strap.part", mirror: xz)
  use screws_n = part("strap_screw.part", copies: 2)
  use screws_s = part("strap_screw.part", copies: 2)
  use catch_n = part("catch.part")
  use catch_s = part("catch.part", mirror: xz)
  use end_screws = part("small_screw.part", copies: 3, head_d: 2.5 mm)
  use ear_screws = part("small_screw.part", copies: 2, shank_d: 2.5 mm, head_d: 5.2 mm, length: 3 mm)
  use catch_screws_n = part("small_screw.part", copies: 2, head_d: 2.6 mm)
  use catch_screws_s = part("small_screw.part", copies: 2, head_d: 2.6 mm)

  joint fn = fixed(body.felt_n, felt_n.base, same_way: true)
  joint fs = fixed(body.felt_s, felt_s.base, same_way: true)
  joint fw = fixed(body.felt_w, felt_w.base, same_way: true)
  joint ra = fixed(body.rails_a, rail_a.face, same_way: true)
  joint rb = fixed(body.rails_b, rail_b.face, same_way: true)
  joint rc = fixed(body.rails_c, rail_c.face, same_way: true)
  joint rd = fixed(body.rails_d, rail_d.face, same_way: true)
  joint ba = fixed(body.button_a, button_a.base, same_way: true)
  joint bb = fixed(body.button_b, button_b.base, same_way: true)
  joint bc = fixed(body.button_c, button_c.base, same_way: true)
  joint bd = fixed(body.button_d, button_d.base, same_way: true)
  // Both plates are drawn open at 0 and hold the film back at 12.95.
  joint es = fixed(body.end_screws, end_screws.top, same_way: true)
  joint ears = fixed(body.ear_seats, ear_screws.top, same_way: true)
  joint csn = fixed(catch_n.screws, catch_screws_n.top, same_way: true)
  joint css = fixed(catch_s.screws, catch_screws_s.top, same_way: true)
  joint lock_n = prismatic(body.slide_n, plate_n.seat, same_way: true, limit: 0..12.95 mm, at: 0 mm)
  joint lock_s = prismatic(body.slide_s, plate_s.seat, same_way: true, limit: 0..12.95 mm, at: 12.95 mm)
  joint sn = fixed(body.bed, strap_n.base, same_way: true)
  joint ss = fixed(body.bed, strap_s.base, same_way: true)
  joint scn = fixed(strap_n.screws, screws_n.under, same_way: true)
  joint scs = fixed(strap_s.screws, screws_s.under, same_way: true)
  joint cn = fixed(body.catch_n, catch_n.base, same_way: true)
  joint cs = fixed(body.catch_n, catch_s.base, same_way: true)

  pose both_open = [lock_n: 0 mm, lock_s: 0 mm]
  pose both_locked = [lock_n: 12.95 mm, lock_s: 12.95 mm]
}
''')
w('small_screw.part.txt','''partdown 3
part "Small screw" {
  material "1018 steel"
  color "#4a4a4e"
  bought
  designation "Countersunk cross-head screw, {shank_d:mm} x {length:mm} mm"
  param shank_d = 1.6 mm in 1..3 mm "Shank"
  param head_d = 2.9 mm in 2..6 mm "Head"
  param length = 4 mm in 2..8 mm "Length"
  sketch shank_plan on xy { shank = circle(d: shank_d) }
  shank = extrude(shank_plan, length, down: true)
  sketch head_half on xz { half = polygon([[0, 0], [head_d / 2, 0], [shank_d / 2, -(head_d - shank_d) / 2], [0, -(head_d - shank_d) / 2]]) }
  head = revolve(head_half, axis: y)
  sketch cross_plan on xy { cross = rect(head_d * 0.55, head_d * 0.13) + rect(head_d * 0.13, head_d * 0.55) }
  cross = cut(cross_plan, depth: 0.3 mm)
  frame top = place(origin: [0, 0, 0], z: [0, 0, 1], x: [1, 0, 0])
}
''')
w('change.json','{"title":"Correct the locking plates","reason":"Outlines missed the video frames."}')
