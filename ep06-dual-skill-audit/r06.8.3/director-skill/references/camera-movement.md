# Camera Movement Handbook — 22 movement patterns

**Important:** The list is a vocabulary, not a requirement to use motion. Parent Skill's LOCK default and exception process override this handbook.

For every movement specify: motivation, start frame, end frame, path, direction, speed profile, duration, subject relationship, focus behavior, axis, stabilization and forbidden motion.

| # | Move | What it does | Strong use | Common failure |
|---|---|---|---|---|
| 1 | Static / locked-off | Camera remains fixed | Tension, performance, precise composition | Unmotivated deadness; accidental drift |
| 2 | Push-in / dolly-in | Camera physically advances | Realization, pressure, intimacy | Model substitutes zoom; overuse |
| 3 | Pull-back / dolly-out | Camera physically retreats | Isolation, reveal of context | Subject scale changes unintentionally |
| 4 | Lateral truck / slide | Camera travels sideways | Reveal, parallax, relation shift | Background slides without spatial logic |
| 5 | Tracking follow | Camera follows subject path | Entrance, walk, chase | Subject drifts out of frame |
| 6 | Leading track | Camera moves backward ahead of subject | Approach, dialogue walk | Camera speed mismatch |
| 7 | Pan | Camera rotates horizontally from fixed position | Follow/reveal across width | Confused with lateral truck |
| 8 | Tilt | Camera rotates vertically from fixed position | Reveal height, look up/down | Confused with crane |
| 9 | Pedestal up/down | Camera body rises/falls vertically | Reveal over obstruction, status | Horizon/framing wobble |
| 10 | Crane / jib up/down | Camera travels on arcing/raised path | Scale reveal, spatial transition | Unmotivated spectacle |
| 11 | Boom / arc | Vertical move with horizontal arc | Layered reveal | Ambiguous path |
| 12 | Orbit / arc-around | Camera moves around subject | Relationship/power shift, reveal | Subject identity/geometry drift |
| 13 | 360 orbit | Full circle around subject | Ritual, transformation, spatial isolation | Over-complex; background discontinuity |
| 14 | Whip pan | Very fast pan between points | Energetic transition, impact accent | Unreadable smear or accidental cut |
| 15 | Handheld | Human-operated micro-movement | Subjective urgency, documentary texture | Random shake without operator intent |
| 16 | Steadicam / gimbal follow | Stabilized moving follow | Fluid traversal, choreography | Weightless movement |
| 17 | Dolly zoom | Camera and focal length counter-adjust | Vertigo, shock, subjective distortion | Often approximated poorly; use only tested |
| 18 | Rack focus | Focus shifts between depth planes | Transfer attention without camera travel | Focus pumping / wrong subject |
| 19 | Zoom in/out | Focal length changes, camera position fixed | Optical emphasis, stylized surveillance | Mistaken for physical dolly |
| 20 | Aerial / drone rise or descend | Elevated camera path | Geography, scale, approach | Scale inconsistency |
| 21 | POV movement | Camera embodies character viewpoint | Discovery, pursuit, disorientation | Viewpoint lacks motivated head/body path |
| 22 | Reveal from occlusion | Camera moves or reframes from behind foreground | Suspense, discovery, layered space | Foreground object teleports or reveals too early |

## Nine important distinctions

1. Push-in vs zoom-in: physical camera travel changes perspective/parallax; zoom changes focal length from a fixed position.
2. Pan vs truck: pan rotates in place; truck translates through space.
3. Tilt vs pedestal: tilt rotates; pedestal translates vertically.
4. Crane vs tilt: crane changes camera position and spatial perspective; tilt changes pointing direction.
5. Orbit vs pan: orbit changes viewpoint around subject; pan keeps camera position fixed.
6. Tracking vs leading: follow trails the subject; leading travels ahead while facing them.
7. Handheld vs shaky footage: handheld has an operator's motivated corrections; random shake is not a style.
8. Rack focus vs camera move: focus plane changes; camera position does not.
9. Dolly zoom vs ordinary zoom: requires coordinated camera translation and focal-length change; use only after a successful test.

## Movement exception registration

Required fields:
- shot ID
- mode `MOVE` or `COMPOUND`
- dramatic reason
- movement names (from this list)
- start composition
- end composition
- direction/path
- approximate angle/distance/height where meaningful
- speed profile (ease-in / constant / ease-out)
- focus behavior
- duration
- axis and subject relationship
- what must remain invariant
- one-shot test take ID and review outcome
- producer approval

Never place the phrase `static locked-off` in a shot whose registered mode requires camera movement. Never add a second unregistered move as decorative embellishment.
