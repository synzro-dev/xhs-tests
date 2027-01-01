# ComfyUI and Still-to-Video Workflow

## 1. Role

This reference borrows workflow concepts from open-source AI filmmaking pipelines: character/reference preparation, world/location plates, storyboard, keyframes, image-to-video, continuation, assembly and QA. It does not require adopting another repository's app or nodes.

## 2. Recommended stages

1. **Character reference:** approved identity and costume assets.
2. **World plate:** empty or environment-only reference when useful.
3. **Storyboard:** composition and blocking sketch per shot.
4. **Keyframe:** final approved first frame; optional end frame if supported.
5. **Video generation:** action + camera + sound prompt in the configured H3 workflow.
6. **Take management:** every generation is a new take; never overwrite a better take.
7. **Assembly:** edit, transitions, sound and color.
8. **QA:** inspect video and compare against the approved shot plan.

## 3. Reference hierarchy

Use references for a specific purpose:
- identity reference: face, hair, costume;
- composition reference: framing and staging;
- environment reference: location and palette;
- prop reference: object design and state;
- previous-frame reference: continuity only if supported and verified.

Do not overload one image with contradictory roles. Record image order and semantic role.

## 4. Workflow verification

Before using a node or feature, record:
- ComfyUI version;
- custom node repository and commit/version;
- workflow JSON path and hash;
- model checkpoint / LoRA / VAE versions;
- input reference paths and order;
- generation settings and seed;
- output take path.

Mark each capability `VERIFIED`, `TESTED`, `UNVERIFIED` or `RETIRED`.

## 5. User's current setup

The user has described a ComfyUI-based local setup and MiniMax H3 as an existing video base model. Do not assume exact GPU/VRAM, node pack, model hash, H3 endpoint, or reference-video support. Read the live project config before giving executable commands.
