# Cinematic QC and Repair
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。

## 1. Two separate audits

**Prompt QC:** Is the prompt complete, consistent and executable?

**Rendered-shot QC:** Does the actual video achieve the approved result?

Never pass a rendered shot merely because its prompt passed.

## 2. P0 / P1 / P2

- **P0 — Must fix:** story beat unreadable; wrong character/identity; cast limit breach; locked camera violated; unregistered movement; axis/geography broken; critical prop/action impossible; dialogue/voice mismatch; parent iron rule violated.
- **P1 — Should fix:** weak composition; movement lacks motivation; action partly unreadable; lighting/eyeline/continuity mismatch; poor cut point; insufficient first/last frame control.
- **P2 — Polish:** minor framing, focus, texture, subtle rhythm or non-critical aesthetic issue.

## 3. Shot review rubric (0–5)

- Narrative function clarity
- Emotional effect
- Composition / hierarchy
- Camera motivation and execution
- Performance / blocking
- Action readability
- Continuity
- Lighting / color
- Editability
- Model feasibility

Score 0 = absent/broken; 3 = usable; 5 = excellent. Any P0 blocks approval regardless of average score.

## 4. Failure codes

`DIR-01` no narrative purpose  
`CAM-01` unmotivated movement  
`CAM-02` wrong move semantics (zoom vs dolly etc.)  
`CAM-03` camera mode contradiction  
`CAM-04` movement path / endpoint missing  
`CMP-01` weak visual hierarchy  
`CMP-02` crop / headroom / look-room error  
`BLK-01` blocking ambiguity  
`BLK-02` prop continuity failure  
`ACT-01` action overloaded  
`ACT-02` contact / reaction unreadable  
`CON-01` axis / eyeline reversal  
`CON-02` first/last frame mismatch  
`LGT-01` lighting direction or palette drift  
`H3-01` six-part schema invalid  
`H3-02` detailed_description word count invalid  
`H3-03` dialogue / voice source mismatch  
`GEN-01` model capability assumed but unverified

## 5. Repair discipline

1. Identify the observable failure.
2. Trace it to one likely cause.
3. Change one major variable per retry.
4. Preserve all other approved constraints.
5. Record input take, change, output take and result.
6. If repair worsens another dimension, retain the better candidate.
7. Escalate unresolved P0 or conflicting constraints to producer.

## 6. Approval

A shot may be marked `APPROVED` only after visual review and explicit producer/authorized reviewer sign-off. A model-generated self-score is supporting evidence only.
