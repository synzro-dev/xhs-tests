# Director Shot Card 统一导演镜头卡 (2.0 二轮补强 2027-01-01)
> 四层架构：CORE / PROJECT PROFILE / EPISODE-SHOT / MODEL ADAPTER。当前PROFILE默认MODEL ADAPTER:H3，输出完整六段式H3 Prompt Pack；通用规则不含模型专属强制。
每镜一卡,六问未答不得进提示词:①剧情作用②观众看到/感受到什么③演员具体做什么④空间移动站位互动⑤摄影机在哪如何动为什么⑥与前后镜剪辑衔接。决策序:戏剧意图→观众信息→情绪→表演→调度→景别构图→运镜→光线风格→剪辑→提示词。禁先定运镜反编理由;禁空泛形容词代动作;摄影机运动≠人物运动,分开写。

## 字段填写说明(合格/不合格示例)
shot_id: 唯一编号含场景。合格 S03-02;不合格「镜头3」。
dramatic_intent.story_function: 本镜不可替代作用。合格「交代没带路引,制造信息差」;不合格「推进剧情」。
dramatic_intent.audience_information: 观众新获得什么。合格「观众先于守卫知道兽耳是假的」;不合格「观众了解情况」。
dramatic_intent.emotional_change: 起→止。合格「自信→尴尬→强撑」;不合格「情绪丰富」。
coverage.shot_size/camera_angle/composition: 景别+角度+主体位置/前景后景/比例锚。合格「近景,平视,巴蒂居左占画高55%,守卫肩前景右虚化」;不合格「中景,构图好看」。
coverage.shot_function/required_details: 覆盖功能与必须看清的细节(道具/表情/站位)。
performance.character_objective: 想达成/掩饰。合格「蒙混过关怕同伴说漏」;不合格「很紧张」。
performance.eye_direction/facial_expression/body_action/hand_action: 可执行动作含时序。合格「眼神先瞟耳朵再瞟阿智,嘴角停半拍,手僵半空」;不合格「表情尴尬,动作自然」。
performance.reaction_timing/performance_rhythm: 触发词/事件、延迟秒数、六步节奏。
blocking.starting_positions/character_paths/spatial_relationship/ending_positions: 左右恒定、距离、路径、轴线侧。合格「阿智恒左巴蒂恒右,距守卫1.5m,巴蒂后退半步结束」;不合格「两人站着对话」。
blocking.continuity_constraints: 服装/道具/光线/发型不可变项与承接状态。
camera.camera_position/movement/movement_motivation/movement_path/speed/focus/ending_frame: LOCK写STATIC+构图意义;MOVE登记动机/起止构图/路径/速度/停止节点。合格「LOCK,固定压迫感,焦点守卫矛尖转阿智脸」;不合格「缓慢推进营造电影感」(无动机)。
action.*: 执行层六段 preparation(预备)/burst(爆发)/trajectory(运动)/contact(接触)/landing(落点)/aftermath(余韵),且必填 story_stages 标注覆盖的剧情层阶段(剧组§44.1 蓄势/逼近/悬念/触发/反应/后果)与映射;无动作镜标N/A+原因(如纯对话镜)。
editing.estimated_duration/cut_in_reason/cut_out_reason/previous/next/sound_design: 时长含停顿,切点原因见editing-director。
execution.model_feasibility/generation_risks/simplification_strategy: 模型稳定区判定、风险、降级方案。
prompt.subject/performance/blocking/camera/lighting/style/negative_constraints: 由上字段编译,不得新增卡外设计;台词原文+VOICE_LOCK归剧组锁定。

## 开始帧/结束帧(必填,具体画面)
first_frame: 人物位置/姿态/表情/道具状态/构图一句可画描述。
last_frame: 同上,且须能被下镜首帧承接(位置/朝向/道具/情绪余韵)。
合格:首「巴蒂双手捧蛋递向守卫,自信笑,阿智左后冷脸」尾「蛋被推回,巴蒂手僵半空笑容停住,母鸡探头」;不合格:首「开始」尾「结束」。

## N/A规则
不适用字段标 N/A+原因,禁留空、禁占位符、禁默认值蒙混。例:action.* N/A(纯对话无动作);camera.movement_path N/A(LOCK)。N/A过多(>1/3字段)须复核是否漏设计。

## 连续性检查(交卡前逐项)
□左右站位与上镜一致 □视线方向互相对应 □屏幕运动方向一致 □道具状态承接 □服装发型光线一致 □首帧承接上镜尾帧 □尾帧可接下镜首帧 □台词窗≤4字/秒 □人数/比例锚合规。任一不过回对应模块修,不进提示词。

## 空卡模板
shot_id:
first_frame:
last_frame:
dramatic_intent: {story_function:, audience_information:, emotional_change:}
coverage: {shot_size:, camera_angle:, composition:, shot_function:, required_details:}
performance: {character_objective:, eye_direction:, facial_expression:, body_action:, hand_action:, reaction_timing:, performance_rhythm:}
blocking: {starting_positions:, character_paths:, spatial_relationship:, ending_positions:, continuity_constraints:}
camera: {camera_position:, movement:, movement_motivation:, movement_path:, speed:, focus:, ending_frame:}
action: {story_stages:, preparation:, burst:, trajectory:, contact:, landing:, aftermath:}
editing: {estimated_duration:, cut_in_reason:, cut_out_reason:, previous_shot_connection:, next_shot_connection:, sound_design:}
execution: {model_feasibility:, generation_risks:, simplification_strategy:}
prompt: {subject:, performance:, blocking:, camera:, lighting:, style:, negative_constraints:}
