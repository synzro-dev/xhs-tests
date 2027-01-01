# Director Shot Card 统一导演镜头卡 (2.0)
shot_id:
dramatic_intent: {story_function:, audience_information:, emotional_change:}
coverage: {shot_size:, camera_angle:, composition:, shot_function:, required_details:}
performance: {character_objective:, eye_direction:, facial_expression:, body_action:, hand_action:, reaction_timing:, performance_rhythm:}
blocking: {starting_positions:, character_paths:, spatial_relationship:, ending_positions:, continuity_constraints:}
camera: {camera_position:, movement:, movement_motivation:, movement_path:, speed:, focus:, ending_frame:}
action: {preparation:, trigger:, main_action:, trajectory:, landing:, reaction:}
editing: {estimated_duration:, cut_in_reason:, cut_out_reason:, previous_shot_connection:, next_shot_connection:, sound_design:}
execution: {model_feasibility:, generation_risks:, simplification_strategy:}
prompt: {subject:, performance:, blocking:, camera:, lighting:, style:, negative_constraints:}
规则:禁空泛形容词代动作;不适用标N/A+原因;摄影机运动≠人物运动;禁只出提示词不出卡;开始/结束状态必填;六问(作用/观众看感/演员做/空间移动/摄影机为何/剪辑衔接)未答不得进提示词。决策序:戏剧意图→观众信息→情绪→表演→调度→景别构图→运镜→光线风格→剪辑→提示词。禁先定运镜反编理由。
